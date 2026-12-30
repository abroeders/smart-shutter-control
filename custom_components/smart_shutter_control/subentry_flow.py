"""The subentry flow for a shutter."""

from __future__ import annotations

from typing import Any

import voluptuous as vol
from homeassistant.components.cover import CoverEntityFeature
from homeassistant.config_entries import (
    SOURCE_RECONFIGURE,
    ConfigSubentryFlow,
    SubentryFlowResult,
)
from homeassistant.const import ATTR_SUPPORTED_FEATURES, CONF_NAME
from homeassistant.helpers import selector

from .blind_steps import BlindSteps
from .calibration_flow import CalibrationSteps
from .const import (
    CONF_AZIMUTH,
    CONF_COVER,
    CONF_FACADE_LIGHT,
    CONF_GLARE_FROM,
    CONF_GLARE_POSITION,
    CONF_GLARE_PROTECTION,
    CONF_HEAT_CLOSED,
    CONF_HEAT_OUTDOOR,
    CONF_HEAT_PROTECTION,
    CONF_HEAT_ROOM,
    CONF_HORIZON,
    CONF_HOT_DAY,
    CONF_LIGHT,
    CONF_LOCKOUT_POSITION,
    CONF_MAX_ELEVATION,
    CONF_MAX_POSITION,
    CONF_MIN_ELEVATION,
    CONF_MIN_POSITION,
    CONF_MOTOR_POWER,
    CONF_OPENED_CONTACT,
    CONF_REFERENCE_MOVES,
    CONF_ROOM_TEMPERATURE,
    CONF_SCHEDULE,
    CONF_SHADING_POSITION,
    CONF_SHUTTER_TYPE,
    CONF_SLAT_MODE,
    CONF_SLAT_OPENING,
    CONF_SLAT_SECONDS,
    CONF_SLATS,
    CONF_SUN_DEPTH,
    CONF_SUN_SOURCE,
    CONF_TILT,
    CONF_TILTED_CONTACT,
    CONF_TRAVEL_TIME,
    CONF_VENTILATION_POSITION,
    CONF_WINDOW_HEIGHT,
    CONF_WINDOW_SILL,
    DEFAULT_SHUTTER,
    OPT_SCHEDULE,
)
from .core.horizon import Horizon, from_rows, rows_from
from .core.horizon import check as check_horizon
from .core.schedule import merged
from .core.slats import SlatMode, SlatSituation
from .docs_links import DocsLinks
from .flow_common import (
    GATE_KEYS,
    INHERIT_CHOICES,
    _is_number,
    _number,
    _sensor,
    _shown_form,
    _stored_input,
    _with_defaults,
    base_placeholders,
    daylight_fields,
    daylight_sensor_field,
    schedule_fields,
)
from .shutter_settings import SLAT_KEYS, is_blind
from .units import temperature_unit

IDENTITY = {  # the first page: what it is; the second page follows the type (#131)
    vol.Required(CONF_COVER): selector.EntitySelector(selector.EntitySelectorConfig(domain="cover")),
    vol.Optional(CONF_NAME): str,
    vol.Required(CONF_SHUTTER_TYPE): selector.SelectSelector(
        selector.SelectSelectorConfig(options=["roller", "venetian"], translation_key="shutter_type")
    ),
}
# hidden on a venetian blind's schedule page: it has no slit and a storm always opens it
NOT_FOR_BLINDS = (
    "weekday_slit",
    "weekend_slit",
    "slit_phase",
    "night_slit",
    "slit_module",
    "storm_position",
)

SHUTTER = {
    vol.Required(CONF_AZIMUTH): _number(0, 359, 1, "°"),
    vol.Required(CONF_TILT): _number(0, 90, 1, "°"),
    vol.Required(CONF_MIN_ELEVATION): _number(0, 90, 1, "°"),
    vol.Required(CONF_MAX_ELEVATION): _number(0, 90, 1, "°"),
    vol.Optional(CONF_ROOM_TEMPERATURE): _sensor("temperature"),
    vol.Optional(CONF_MOTOR_POWER): _sensor("power"),
    vol.Optional(CONF_TRAVEL_TIME): _number(5, 300, 0.5, "s"),
    vol.Required(CONF_MAX_POSITION): _number(0, 100, 5, "%"),
    vol.Required(CONF_MIN_POSITION): _number(0, 100, 5, "%"),
    vol.Required(CONF_REFERENCE_MOVES): _number(0, 20, 1),
    vol.Required(CONF_HEAT_PROTECTION): selector.BooleanSelector(),
    vol.Required(CONF_SHADING_POSITION): _number(0, 100, 5, "%"),
    vol.Required(CONF_HEAT_CLOSED): selector.SelectSelector(
        selector.SelectSelectorConfig(options=["closed", "slit"], translation_key="heat_closed")
    ),
    vol.Optional(CONF_WINDOW_SILL): _number(0, 300, 1, "cm"),
    vol.Optional(CONF_WINDOW_HEIGHT): _number(10, 400, 1, "cm"),
    vol.Optional(CONF_SUN_DEPTH): _number(0, 10, 0.1, "m"),
    vol.Optional(CONF_HEAT_OUTDOOR): _number(-10, 40, 0.5, "°C"),
    vol.Optional(CONF_HEAT_ROOM): _number(10, 35, 0.5, "°C"),
    vol.Optional(CONF_HOT_DAY): _number(15, 45, 0.5, "°C"),
    vol.Required(CONF_GLARE_PROTECTION): selector.BooleanSelector(),
    vol.Required(CONF_GLARE_POSITION): _number(0, 100, 5, "%"),
    vol.Required(CONF_GLARE_FROM): _number(10, 100, 5, "%"),
}

_CONTACT = selector.EntitySelector(selector.EntitySelectorConfig(domain="binary_sensor"))
CONTACTS = {  # (#49)
    vol.Optional(CONF_OPENED_CONTACT): _CONTACT,
    vol.Optional(CONF_TILTED_CONTACT): _CONTACT,
    vol.Required(CONF_LOCKOUT_POSITION): _number(0, 100, 5, "%"),
    vol.Optional(CONF_VENTILATION_POSITION): _number(0, 100, 5, "%"),
}


HORIZON_TABLE_LABELS = {
    "en": {"azimuth": "Sun direction (°)", "elevation": "Lowest elevation (°)"},
    "nl": {"azimuth": "Zonrichting (°)", "elevation": "Laagste zonshoogte (°)"},
}


def _without_fields(data: dict[str, Any], schema: dict) -> dict[str, Any]:
    keys = {str(k) for k in schema}
    return {k: v for k, v in data.items() if k not in keys}


class ShutterSubentryFlow(BlindSteps, DocsLinks, CalibrationSteps, ConfigSubentryFlow):
    """Add or change one shutter."""

    docs_flow = "shutter"
    _sensor_choice: dict[str, Any] | None = None  # the daylight sensor picked on the first page

    _identity: dict[str, Any]  # the first page
    _details: tuple[dict, dict[str, Any]]  # the second page's schema and input

    def _features(self, cover: str) -> int:
        state = self.hass.states.get(cover)
        return int(state.attributes.get(ATTR_SUPPORTED_FEATURES, 0)) if state else 0

    def _cover_errors(self, cover: str, subentry_id: str | None) -> dict[str, str]:
        errors: dict[str, str] = {}
        if self.hass.states.get(cover) is not None and not self._features(cover) & (
            CoverEntityFeature.SET_POSITION
        ):
            errors[CONF_COVER] = "no_position"
        for sub in self._get_entry().subentries.values():
            if sub.subentry_id != subentry_id and sub.data.get(CONF_COVER) == cover:
                errors[CONF_COVER] = "already_configured"
        return errors

    @staticmethod
    def _errors(user_input: dict[str, Any]) -> dict[str, str]:
        errors: dict[str, str] = {}
        if user_input[CONF_MIN_ELEVATION] >= user_input[CONF_MAX_ELEVATION]:
            errors[CONF_MAX_ELEVATION] = "elevation_order"
        if user_input[CONF_MIN_POSITION] > user_input[CONF_MAX_POSITION]:
            errors[CONF_MIN_POSITION] = "minimum_order"
        return errors

    def _title(self, data: dict[str, Any]) -> str:
        if data.get(CONF_NAME):
            return data[CONF_NAME]
        state = self.hass.states.get(data[CONF_COVER])
        return state.name if state else data[CONF_COVER]

    def _slat_modes(self, cover: str) -> list[str]:
        """What the cover can do for its slats; the tilt position first, it is the default."""
        features = self._features(cover)
        short = CoverEntityFeature.OPEN | CoverEntityFeature.STOP
        return [
            *([SlatMode.TILT.value] if features & CoverEntityFeature.SET_TILT_POSITION else []),
            *([SlatMode.SHORT.value] if features & short == short else []),
        ]

    def _schema(self) -> dict:
        """The second page: the fields that fit the type and the cover; a facade light sensor only when the
        sun source is light sensors."""
        schema = dict(SHUTTER)
        if is_blind(self._identity):
            schema = {k: v for k, v in schema.items() if str(k) != CONF_HEAT_CLOSED}
            if modes := self._slat_modes(self._identity[CONF_COVER]):
                schema[vol.Required(CONF_SLATS)] = selector.BooleanSelector()
                schema[vol.Required(CONF_SLAT_MODE)] = selector.SelectSelector(
                    selector.SelectSelectorConfig(options=modes, translation_key="slat_mode")
                )
                if SlatMode.TILT.value in modes:
                    schema[vol.Required(CONF_SLAT_OPENING)] = _number(0, 100, 5, "%")
                if SlatMode.SHORT.value in modes:
                    schema[vol.Required(CONF_SLAT_SECONDS)] = _number(1, 10, 0.5, "s")
        if self._get_entry().data.get(CONF_SUN_SOURCE) == "light":
            schema[vol.Optional(CONF_FACADE_LIGHT)] = _sensor("illuminance")
        return schema

    def _defaults(self) -> dict[str, Any]:
        """The defaults of the second page, then what is stored."""
        stored: dict[str, Any] = {}
        if self.source == SOURCE_RECONFIGURE:
            stored = dict(self._get_reconfigure_subentry().data)
        values = {**DEFAULT_SHUTTER, **stored}
        modes = self._slat_modes(self._identity[CONF_COVER]) if is_blind(self._identity) else []
        if modes and values.get(CONF_SLAT_MODE) not in modes:
            values[CONF_SLAT_MODE] = modes[0]
        return values

    async def _identity_step(
        self, step_id: str, user_input: dict[str, Any] | None, values: dict[str, Any], subentry_id: str | None
    ) -> SubentryFlowResult:
        errors: dict[str, str] = {}
        if user_input is not None:
            errors = self._cover_errors(user_input[CONF_COVER], subentry_id)
            if not errors:
                self._identity = dict(user_input)
                return await self.async_step_details()
        return self.async_show_form(
            step_id=step_id,
            data_schema=_shown_form(self.hass, IDENTITY, {**values, **(user_input or {})}),
            errors=errors,
        )

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> SubentryFlowResult:
        return await self._identity_step("user", user_input, DEFAULT_SHUTTER, None)

    async def async_step_details(self, user_input: dict[str, Any] | None = None) -> SubentryFlowResult:
        errors: dict[str, str] = {}
        schema = self._schema()
        if user_input is not None:
            user_input = _stored_input(self.hass, schema, user_input, self._defaults())
            errors = self._errors(user_input)
            if not errors:
                if is_blind(self._identity) and user_input.get(CONF_SLATS):
                    self._details = (schema, user_input)
                    return await self.async_step_slat_openings()
                return self._save(schema, user_input)
        values = {**self._defaults(), **(user_input or {})}
        return self.async_show_form(
            step_id="details", data_schema=_shown_form(self.hass, schema, values), errors=errors
        )

    async def async_step_slat_openings(self, user_input: dict[str, Any] | None = None) -> SubentryFlowResult:
        """The opening of the other situations (#135), in the unit of the chosen slat control."""
        schema, details = self._details
        mode = SlatMode(details[CONF_SLAT_MODE])
        field = _number(0, 100, 5, "%") if mode is SlatMode.TILT else _number(0, 10, 0.5, "s")
        openings = {
            vol.Required(key): field
            for what, key in SLAT_KEYS[mode].items()
            if what != SlatSituation.PROTECTION
        }
        if user_input is not None:
            return self._save({**schema, **openings}, {**details, **user_input})
        return self.async_show_form(
            step_id="slat_openings", data_schema=_shown_form(self.hass, openings, self._defaults())
        )

    def _save(self, schema: dict, details: dict[str, Any]) -> SubentryFlowResult:
        data = {**self._identity, **details}
        if self.source != SOURCE_RECONFIGURE:
            return self.async_create_entry(title=self._title(data), data=data, unique_id=data[CONF_COVER])
        subentry = self._get_reconfigure_subentry()
        # a cleared optional field must be removed, not kept: replace the fields of both pages; the settings
        # of the other type are not on the form and stay
        return self.async_update_and_abort(
            self._get_entry(),
            subentry,
            title=self._title(data),
            data={**_without_fields(dict(subentry.data), {**IDENTITY, **schema}), **data},
            unique_id=data[CONF_COVER],
        )

    # --- reconfigure: a menu ------------------------------------------------------------------------
    async def async_step_reconfigure(self, user_input: dict[str, Any] | None = None) -> SubentryFlowResult:
        return self.async_show_menu(
            step_id="reconfigure",
            menu_options=[
                "settings",
                "schedule",
                "schedule_reset",
                "daylight",
                "calibrate",
                "add_point",
                "horizon",
                "contacts",
            ],
        )

    async def async_step_settings(self, user_input: dict[str, Any] | None = None) -> SubentryFlowResult:
        subentry = self._get_reconfigure_subentry()
        values = {**DEFAULT_SHUTTER, **dict(subentry.data)}
        return await self._identity_step("settings", user_input, values, subentry.subentry_id)

    # --- schedule overrides -----------------------------------------------------------------------
    def _base_schedule(self) -> dict[str, Any]:
        return merged(self._get_entry().options.get(OPT_SCHEDULE), None)

    def _shown_base(self) -> dict[str, Any]:
        """The base schedule with its temperature in the user's unit (#65)."""
        base = self._base_schedule()
        if _is_number(base.get("winter_closed_below")):
            unit = temperature_unit(self.hass)
            base["winter_closed_below"] = f"{unit.shown(base['winter_closed_below']):g} {unit.unit}"
        return base

    async def async_step_schedule(self, user_input: dict[str, Any] | None = None) -> SubentryFlowResult:
        subentry = self._get_reconfigure_subentry()
        fields = schedule_fields(base=False)
        hidden = NOT_FOR_BLINDS if is_blind(subentry.data) else ()
        fields = {k: v for k, v in fields.items() if str(k) not in hidden}
        if user_input is not None:
            previous = dict(subentry.data.get(CONF_SCHEDULE) or {})
            user_input = _stored_input(self.hass, fields, user_input, previous)
            overrides = {k: v for k, v in user_input.items() if v not in (None, "", "inherit")}
            overrides |= {
                k: previous[k] for k in (*GATE_KEYS, *hidden) if k in previous
            }  # the daylight page's settings and the hidden ones stay
            return self.async_update_and_abort(
                self._get_entry(), subentry, data_updates={CONF_SCHEDULE: overrides}
            )
        overrides = dict(subentry.data.get(CONF_SCHEDULE) or {})
        shown = {**dict.fromkeys(INHERIT_CHOICES, "inherit"), **overrides}
        return self.async_show_form(
            step_id="schedule",
            data_schema=_shown_form(self.hass, fields, shown),
            description_placeholders=base_placeholders(self._shown_base(), self.hass.config.language),
        )

    # --- daylight gate (#121): a sensor page, then the levels page when there is a sensor -----------------
    def _base_has_light(self) -> bool:
        entry = self._get_entry()
        return bool(self._base_schedule().get("light_sensor") or entry.data.get(CONF_LIGHT))

    def _save_daylight(self, values: dict[str, Any]) -> SubentryFlowResult:
        subentry = self._get_reconfigure_subentry()
        overrides = {k: v for k, v in (subentry.data.get(CONF_SCHEDULE) or {}).items() if k not in GATE_KEYS}
        overrides |= {k: v for k, v in values.items() if v not in (None, "", "inherit")}
        return self.async_update_and_abort(
            self._get_entry(), subentry, data_updates={CONF_SCHEDULE: overrides}
        )

    async def async_step_daylight(self, user_input: dict[str, Any] | None = None) -> SubentryFlowResult:
        overrides = dict(self._get_reconfigure_subentry().data.get(CONF_SCHEDULE) or {})
        if user_input is not None:
            self._sensor_choice = {"light_sensor": user_input.get("light_sensor") or None}
            if user_input.get("light_sensor") or self._base_has_light():
                return await self.async_step_daylight_levels()
            return self._save_daylight(self._sensor_choice)  # no sensor anywhere: no gate
        return self.async_show_form(
            step_id="daylight", data_schema=_with_defaults(daylight_sensor_field(), overrides)
        )

    async def async_step_daylight_levels(
        self, user_input: dict[str, Any] | None = None
    ) -> SubentryFlowResult:
        fields = daylight_fields(base=False)
        if user_input is not None:
            return self._save_daylight(
                {**(self._sensor_choice or {}), **{k: user_input.get(k) for k in fields}}
            )
        overrides = dict(self._get_reconfigure_subentry().data.get(CONF_SCHEDULE) or {})
        shown = {"light_gate": "inherit", **overrides}
        return self.async_show_form(
            step_id="daylight_levels",
            data_schema=_with_defaults(fields, shown),
            description_placeholders=base_placeholders(self._shown_base(), self.hass.config.language),
        )

    async def async_step_schedule_reset(self, user_input: dict[str, Any] | None = None) -> SubentryFlowResult:
        return self.async_update_and_abort(
            self._get_entry(), self._get_reconfigure_subentry(), data_updates={CONF_SCHEDULE: {}}
        )

    # --- horizon table (#54) -------------------------------------------------------------------------
    def _horizon_schema(self) -> dict:
        labels = HORIZON_TABLE_LABELS.get((self.hass.config.language or "en")[:2], HORIZON_TABLE_LABELS["en"])

        def number(low: float, high: float) -> dict:
            return {
                "number": {
                    "min": low,
                    "max": high,
                    "step": 0.1,
                    "mode": "box",
                    "unit_of_measurement": "°",
                }
            }

        rows = selector.ObjectSelector(
            selector.ObjectSelectorConfig(
                multiple=True,
                label_field="azimuth",
                fields={
                    "azimuth": {
                        "label": labels["azimuth"],
                        "required": True,
                        "selector": number(0, 360),
                    },
                    "elevation": {
                        "label": labels["elevation"],
                        "required": True,
                        "selector": number(0, 60),
                    },
                },
            )
        )
        return {vol.Required("rows"): rows}

    async def async_step_horizon(self, user_input: dict[str, Any] | None = None) -> SubentryFlowResult:
        subentry = self._get_reconfigure_subentry()
        errors: dict[str, str] = {}
        if user_input is not None:
            rows = [r for r in user_input.get("rows") or [] if isinstance(r, dict)]
            problems = check_horizon(rows)
            if problems:
                errors["base"] = problems[0]
            else:
                return self.async_update_and_abort(
                    self._get_entry(),
                    subentry,
                    data_updates={CONF_HORIZON: from_rows(rows).as_data()},
                )
        stored = Horizon.from_data(subentry.data.get(CONF_HORIZON))
        values = {"rows": rows_from(stored), **(user_input or {})}
        return self.async_show_form(
            step_id="horizon", data_schema=_with_defaults(self._horizon_schema(), values), errors=errors
        )

    async def async_step_contacts(self, user_input: dict[str, Any] | None = None) -> SubentryFlowResult:
        subentry = self._get_reconfigure_subentry()
        if user_input is not None:
            return self.async_update_and_abort(
                self._get_entry(),
                subentry,
                data={**_without_fields(dict(subentry.data), CONTACTS), **user_input},
            )
        values = {**DEFAULT_SHUTTER, **dict(subentry.data)}
        return self.async_show_form(step_id="contacts", data_schema=_with_defaults(CONTACTS, values))
