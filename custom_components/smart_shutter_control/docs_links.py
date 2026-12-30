"""Links from the configuration pages to the documentation site (#121).

Home Assistant forms cannot put an icon next to one field, so every page carries a documentation link in its
description. It is Markdown, so Home Assistant opens it in a new tab. A test checks every page and anchor
against the headings in `docs/`.
"""

from __future__ import annotations

from typing import Any

DOCS_SITE = "https://abroeders.github.io/smart-shutter-control/"  # `site_url` in mkdocs.yml (tested)

CONFIGURATION = "configuration"
CALIBRATION = "calibration"

# (flow, step) -> (page, anchor): the flows are config, options (the base controller) and shutter
LINKS: dict[tuple[str, str], tuple[str, str]] = {
    ("config", "user"): ("installation", "add-the-base-controller"),
    ("config", "sources"): (CONFIGURATION, "sources"),
    ("config", "reconfigure"): (CONFIGURATION, "sources"),
    ("config", "pv"): (CONFIGURATION, "sources"),
    ("config", "light"): (CONFIGURATION, "sources"),
    ("options", "init"): (CONFIGURATION, "base-settings-configure"),
    ("options", "schedule"): (CONFIGURATION, "schedule"),
    ("options", "daylight"): (CONFIGURATION, "daylight-gate"),
    ("options", "daylight_levels"): (CONFIGURATION, "daylight-gate"),
    ("options", "holidays"): (CONFIGURATION, "holidays"),
    ("options", "holiday_days"): (CONFIGURATION, "holidays"),
    ("options", "sun"): (CONFIGURATION, "sun"),
    ("options", "storm"): (CONFIGURATION, "storm-and-frost"),
    ("options", "winter"): (CONFIGURATION, "winter"),
    ("options", "away"): (CONFIGURATION, "away-and-holiday"),
    ("options", "language"): (CONFIGURATION, "language"),
    ("shutter", "user"): ("installation", "add-the-shutters"),
    ("shutter", "reconfigure"): (CONFIGURATION, "a-shutter"),
    ("shutter", "settings"): (CONFIGURATION, "settings"),
    ("shutter", "details"): (CONFIGURATION, "settings"),
    ("shutter", "slat_openings"): (CONFIGURATION, "settings"),
    ("shutter", "schedule"): (CONFIGURATION, "schedule-overrides"),
    ("shutter", "daylight"): (CONFIGURATION, "daylight-overrides"),
    ("shutter", "daylight_levels"): (CONFIGURATION, "daylight-overrides"),
    ("shutter", "horizon"): (CONFIGURATION, "horizon"),
    ("shutter", "contacts"): (CONFIGURATION, "window-and-door-contacts"),
    ("shutter", "calibrate"): (CALIBRATION, "two-ways"),
    ("shutter", "cal_assistant"): (CALIBRATION, "the-assistant"),
    ("shutter", "cal_measure"): (CALIBRATION, "the-assistant"),
    ("shutter", "cal_lift"): (CALIBRATION, "the-assistant"),
    ("shutter", "cal_review"): (CALIBRATION, "the-assistant"),
    ("shutter", "cal_table"): (CALIBRATION, "edit-the-table"),
    ("shutter", "cal_table_review"): (CALIBRATION, "edit-the-table"),
    ("shutter", "add_point"): (CALIBRATION, "edit-the-table"),
}


def docs_placeholders(flow: str, step: str) -> dict[str, str]:
    """Where a step's documentation is: site, page and heading; the front page for a step without an entry.

    A flow only knows the server's language, not that of the user's profile. Home Assistant picks the
    translation file by the profile, so each file builds its own link from these parts.
    """
    page, anchor = LINKS.get((flow, step.removesuffix("_blind")), ("", ""))  # a blind's step (#137)
    return {"docs_site": DOCS_SITE, "docs_page": f"{page}/" if page else "", "docs_anchor": anchor}


class DocsLinks:
    """Mixin for the flows: every form and menu gets the link parts for its description text."""

    docs_flow = "config"

    def _with_docs(self, kwargs: dict[str, Any]) -> dict[str, Any]:
        parts = docs_placeholders(self.docs_flow, kwargs.get("step_id", ""))
        placeholders = {**parts, **(kwargs.get("description_placeholders") or {})}
        return {**kwargs, "description_placeholders": placeholders}

    def async_show_form(self, **kwargs: Any) -> Any:
        return super().async_show_form(**self._with_docs(kwargs))  # type: ignore[misc]

    def async_show_progress(self, **kwargs: Any) -> Any:
        return super().async_show_progress(**self._with_docs(kwargs))  # type: ignore[misc]

    def async_show_menu(self, **kwargs: Any) -> Any:
        return super().async_show_menu(**self._with_docs(kwargs))  # type: ignore[misc]
