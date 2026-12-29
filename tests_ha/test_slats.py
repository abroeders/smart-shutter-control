"""Venetian blinds in Home Assistant (#131): the form, the slat step and the storm."""

from dataclasses import dataclass

import pytest
from homeassistant.core import HomeAssistant, ServiceCall

from custom_components.smart_shutter_control import controller as controller_module
from custom_components.smart_shutter_control.core.model import Decision, Reason
from custom_components.smart_shutter_control.core.rules import RuleChain
from custom_components.smart_shutter_control.core.slats import SlatStatus

from .conftest import LIVING, add_shutter, mock_moves, setup_base

TILT = 15 | 128  # open, close, set position, stop + set tilt position


@dataclass
class Rule:
    position: int
    reason: Reason
    priority: int = 30

    def propose(self, ctx):
        return Decision(self.position, self.reason)


def at(hass: HomeAssistant, position: int, features: int = 15) -> None:
    hass.states.async_set(LIVING, "open", {"current_position": position, "supported_features": features})


@pytest.fixture(autouse=True)
def no_waiting(monkeypatch) -> None:
    monkeypatch.setattr(controller_module, "SETTLE", 0.0)


async def blind(hass: HomeAssistant, features: int = 15, **extra):
    at(hass, 100, features)
    entry = await setup_base(hass)
    await add_shutter(hass, entry, LIVING, shutter_type="venetian", **extra)
    calls = mock_moves(hass)
    controller = next(iter(entry.runtime_data.shutters.values()))
    return entry, controller, calls


async def protect(hass, entry, controller, position: int, reason: Reason = Reason.SUN) -> None:
    controller.chain = RuleChain([Rule(position, reason)])
    controller.last_target = None
    await entry.runtime_data.async_tick()


async def test_short_move_after_sun_protection(hass: HomeAssistant, covers) -> None:
    entry, controller, calls = await blind(hass, slat_seconds=1)
    stops: list[ServiceCall] = []

    async def stop(call: ServiceCall) -> None:
        stops.append(call)

    hass.services.async_register("cover", "stop_cover", stop)
    await protect(hass, entry, controller, 30)
    assert controller.slats.status is SlatStatus.PENDING
    at(hass, 30)
    await hass.async_block_till_done()
    assert [c.service for c in calls] == ["set_cover_position", "open_cover"] and len(stops) == 1
    at(hass, 34)
    await hass.async_block_till_done()
    assert controller.slats.status is SlatStatus.DONE and controller.slats.rise == 4
    assert not controller.pause.on and not controller.arrival.active and not controller.stuck
    await protect(hass, entry, controller, 30)
    assert len(calls) == 2  # the blind is not sent down again


async def test_tilt_after_glare_protection(hass: HomeAssistant, covers) -> None:
    entry, controller, _ = await blind(hass, features=TILT, slat_opening=40)
    tilts: list[ServiceCall] = []

    async def tilt(call: ServiceCall) -> None:
        tilts.append(call)

    hass.services.async_register("cover", "set_cover_tilt_position", tilt)
    await protect(hass, entry, controller, 30, Reason.GLARE)
    at(hass, 30, TILT)
    await hass.async_block_till_done()
    assert [c.data["tilt_position"] for c in tilts] == [40]
    at(hass, 30, TILT)
    await hass.async_block_till_done()
    assert len(tilts) == 1  # once per move


async def test_no_step_after_the_schedule_or_for_a_roller_shutter(hass: HomeAssistant, covers) -> None:
    entry, controller, calls = await blind(hass)
    await protect(hass, entry, controller, 30, Reason.SCHEDULE)
    at(hass, 30)
    await hass.async_block_till_done()
    assert controller.slats.status is SlatStatus.NONE
    assert [c.service for c in calls] == ["set_cover_position"]


async def test_a_blind_in_a_storm(hass: HomeAssistant, covers) -> None:
    _, controller, calls = await blind(hass, max_position=80)
    controller.storm = True
    at(hass, 30)
    await controller.async_manual(0)
    assert calls[-1].service == "open_cover"
    assert controller.schedule_values["slit_phase"] is False


async def test_the_form_follows_the_type(hass: HomeAssistant, covers) -> None:
    at(hass, 100, TILT)
    entry = await setup_base(hass)
    result = await hass.config_entries.subentries.async_init(
        (entry.entry_id, "shutter"), context={"source": "user"}
    )
    result = await hass.config_entries.subentries.async_configure(
        result["flow_id"], {"cover": LIVING, "shutter_type": "venetian"}
    )
    fields = {str(k) for k in result["data_schema"].schema}
    assert {"slats", "slat_mode", "slat_opening", "slat_seconds"} <= fields
    assert "heat_closed" not in fields
