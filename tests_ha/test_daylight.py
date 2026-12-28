"""The daylight gate in Home Assistant (#121): the pages, the documentation links and a gated morning."""

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.helpers import entity_registry as er
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.smart_shutter_control.const import DEFAULT_OPTIONS, DOMAIN, OPT_SCHEDULE
from custom_components.smart_shutter_control.docs_links import DOCS_SITE

from .conftest import LIVING, OUTDOOR, add_shutter, mock_moves, setup_base

LUX = "sensor.outdoor_lux"


def eid(hass: HomeAssistant, entry, key: str) -> str:
    sub = next(iter(entry.subentries))
    return er.async_get(hass).async_get_entity_id("sensor", DOMAIN, f"{entry.entry_id}_{sub}_{key}")


def lux(hass: HomeAssistant, value: float) -> None:
    hass.states.async_set(LUX, str(value), {"device_class": "illuminance", "unit_of_measurement": "lx"})


@pytest.fixture
async def amsterdam(hass: HomeAssistant, freezer):
    await hass.config.async_set_time_zone("Europe/Amsterdam")
    hass.config.latitude, hass.config.longitude = 52.0, 5.0
    return freezer


async def open_page(hass: HomeAssistant, entry, step: str):
    result = await hass.config_entries.options.async_init(entry.entry_id)
    return await hass.config_entries.options.async_configure(result["flow_id"], {"next_step_id": step})


async def test_without_a_light_sensor_there_are_no_levels(hass: HomeAssistant, covers) -> None:
    entry = await setup_base(hass)
    result = await open_page(hass, entry, "daylight")
    assert result["step_id"] == "daylight"
    placeholders = result["description_placeholders"]
    assert placeholders["docs_site"] == DOCS_SITE
    assert (placeholders["docs_page"], placeholders["docs_anchor"]) == ("configuration/", "daylight-gate")
    result = await hass.config_entries.options.async_configure(result["flow_id"], {})
    assert result["type"] is FlowResultType.CREATE_ENTRY  # no second page, the gate stays off
    assert result["data"][OPT_SCHEDULE]["light_gate"] is False


async def test_a_sensor_opens_the_levels_page(hass: HomeAssistant, covers) -> None:
    entry = await setup_base(hass)
    result = await open_page(hass, entry, "daylight")
    result = await hass.config_entries.options.async_configure(result["flow_id"], {"light_sensor": LUX})
    assert result["step_id"] == "daylight_levels"
    assert {str(k) for k in result["data_schema"].schema} == {
        "light_gate",
        "morning_lux",
        "dusk_lux",
        "evening_lux",
        "light_hold",
        "open_latest",
    }
    result = await hass.config_entries.options.async_configure(
        result["flow_id"],
        {"light_gate": True, "morning_lux": 300, "evening_lux": 150, "light_hold": 5},
    )
    saved = result["data"][OPT_SCHEDULE]
    assert saved["light_gate"] is True and saved["light_sensor"] == LUX and saved["morning_lux"] == 300


async def test_the_schedule_page_keeps_the_daylight_settings(hass: HomeAssistant, covers) -> None:
    entry = await setup_base(hass)
    result = await open_page(hass, entry, "daylight")
    result = await hass.config_entries.options.async_configure(result["flow_id"], {"light_sensor": LUX})
    await hass.config_entries.options.async_configure(
        result["flow_id"], {"light_gate": True, "morning_lux": 300}
    )
    await hass.async_block_till_done()
    result = await open_page(hass, entry, "schedule")
    result = await hass.config_entries.options.async_configure(result["flow_id"], result["data_schema"]({}))
    assert result["data"][OPT_SCHEDULE]["light_gate"] is True
    assert result["data"][OPT_SCHEDULE]["morning_lux"] == 300


async def test_a_shutter_without_any_sensor_gets_no_levels(hass: HomeAssistant, covers) -> None:
    entry = await setup_base(hass)
    await add_shutter(hass, entry, LIVING)
    sub = next(iter(entry.subentries))
    result = await entry.start_subentry_reconfigure_flow(hass, sub)
    result = await hass.config_entries.subentries.async_configure(
        result["flow_id"], {"next_step_id": "daylight"}
    )
    assert result["step_id"] == "daylight"
    result = await hass.config_entries.subentries.async_configure(result["flow_id"], {})
    assert result["type"] is FlowResultType.ABORT and result["reason"] == "reconfigure_successful"


async def test_a_gated_morning_waits_for_the_light(hass: HomeAssistant, covers, amsterdam) -> None:
    amsterdam.move_to("2026-12-15 08:00:00+01:00")  # a Tuesday
    hass.states.async_set(LIVING, "closed", {"current_position": 0, "supported_features": 15})
    lux(hass, 50)
    schedule = {
        "slit_phase": False,
        "weekday_open": "07:00",
        "dusk_phase": False,
        "light_gate": True,
        "light_sensor": LUX,
        "morning_lux": 400,
        "light_hold": 10,
        "open_latest": "09:30",
    }
    entry = MockConfigEntry(
        domain=DOMAIN,
        title="House",
        data={"outdoor_temperature": OUTDOOR},
        options={**DEFAULT_OPTIONS, OPT_SCHEDULE: schedule},
    )
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    calls = mock_moves(hass)
    await add_shutter(hass, entry, LIVING)

    async def tick() -> None:
        await entry.runtime_data.async_tick()
        await hass.async_block_till_done()

    await tick()
    assert not calls  # 08:00: dark, the shutter stays closed
    attributes = hass.states.get(eid(hass, entry, "next_action")).attributes
    assert attributes["light_gate"] == "waiting"
    lux(hass, 600)
    await tick()  # the level is reached, the hold time starts
    assert not calls
    amsterdam.move_to("2026-12-15 08:05:00+01:00")
    await tick()
    assert not calls
    amsterdam.move_to("2026-12-15 08:11:00+01:00")
    await tick()
    assert calls[-1].data["position"] == 100
    assert hass.states.get(eid(hass, entry, "next_action")).attributes["light_gate"] in ("waiting", "passed")
