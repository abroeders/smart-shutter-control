"""Venetian blinds in Home Assistant (#131): the form, the slat step and the storm."""

import json
from dataclasses import dataclass
from pathlib import Path

import pytest
from homeassistant.core import HomeAssistant, ServiceCall

from custom_components.smart_shutter_control import controller as controller_module
from custom_components.smart_shutter_control.blind_steps import ABORTS, PROGRESS, STEPS
from custom_components.smart_shutter_control.core.model import Decision, Reason
from custom_components.smart_shutter_control.core.rules import RuleChain
from custom_components.smart_shutter_control.core.schedule import Phase
from custom_components.smart_shutter_control.core.slats import SlatStatus

from .conftest import LIVING, add_shutter, mock_moves, setup_base

TRANSLATIONS = Path(__file__).parents[1] / "custom_components" / "smart_shutter_control" / "translations"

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


async def blind(hass: HomeAssistant, features: int = 15, start: int = 100, **extra):
    at(hass, start, features)
    entry = await setup_base(hass)
    await add_shutter(hass, entry, LIVING, shutter_type="venetian", **extra)
    calls = mock_moves(hass)
    controller = next(iter(entry.runtime_data.shutters.values()))
    # the day phase, whatever the clock says: at night a move goes to the closed end first (#127)
    controller.rules.schedule.phase = lambda now: Phase.DAY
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


async def test_a_dark_morning_opens_the_slats(hass: HomeAssistant, covers, monkeypatch) -> None:
    # closed since the night: a jump to 0 after the setup would count as a manual move
    entry, controller, calls = await blind(hass, features=TILT, start=0, slat_opening_dark=20)
    tilts: list[ServiceCall] = []

    async def tilt(call: ServiceCall) -> None:
        tilts.append(call)

    hass.services.async_register("cover", "set_cover_tilt_position", tilt)
    controller.arrival.cancel()  # by day the setup sends it up, which never arrives here
    monkeypatch.setattr(controller.schedule, "morning_waiting", lambda now: True)
    await protect(hass, entry, controller, 0, Reason.SCHEDULE)
    await hass.async_block_till_done()
    assert [c.data["tilt_position"] for c in tilts] == [20]
    assert not controller.pause.on and not calls
    monkeypatch.setattr(controller.schedule, "morning_waiting", lambda now: False)
    await protect(hass, entry, controller, 100, Reason.SCHEDULE)  # light enough: up as usual
    at(hass, 100, TILT)
    await hass.async_block_till_done()
    assert calls[-1].service == "open_cover" and len(tilts) == 1
    assert controller.slats.status is SlatStatus.NONE


async def test_a_smaller_short_opening_sends_the_position_again(hass: HomeAssistant, covers) -> None:
    entry, controller, calls = await blind(hass, slat_seconds=1)
    stops: list[ServiceCall] = []

    async def stop(call: ServiceCall) -> None:
        stops.append(call)

    hass.services.async_register("cover", "stop_cover", stop)
    await protect(hass, entry, controller, 30)
    at(hass, 30)
    await hass.async_block_till_done()
    at(hass, 34)
    await hass.async_block_till_done()
    await protect(hass, entry, controller, 30, Reason.SCHEDULE)  # this time of day: slats closed
    assert [c.service for c in calls] == ["set_cover_position", "open_cover", "set_cover_position"]
    assert calls[-1].data["position"] == 30 and controller.slats.status is SlatStatus.NONE


async def test_the_second_page_asks_the_openings(hass: HomeAssistant, covers) -> None:
    at(hass, 100)
    entry = await setup_base(hass)
    result = await hass.config_entries.subentries.async_init(
        (entry.entry_id, "shutter"), context={"source": "user"}
    )
    result = await hass.config_entries.subentries.async_configure(
        result["flow_id"], {"cover": LIVING, "shutter_type": "venetian"}
    )
    result = await hass.config_entries.subentries.async_configure(result["flow_id"], {"azimuth": 180})
    assert result["step_id"] == "slat_openings"
    assert {str(k) for k in result["data_schema"].schema} == {
        f"slat_seconds_{what}" for what in ("dark", "open", "dusk", "night")
    }
    result = await hass.config_entries.subentries.async_configure(result["flow_id"], {"slat_seconds_dark": 2})
    assert result["type"] == "create_entry" and result["data"]["slat_seconds_dark"] == 2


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


async def test_a_blind_cover_is_named_after_its_type(hass: HomeAssistant, covers) -> None:
    await blind(hass)
    state = hass.states.get("cover.living_room_blind")
    assert state is not None and state.attributes["friendly_name"] == "living room Blind"


async def test_a_blind_has_its_own_texts(hass: HomeAssistant, covers) -> None:
    entry, controller, _ = await blind(hass)
    flows = hass.config_entries.subentries
    result = await flows.async_init(
        (entry.entry_id, "shutter"), context={"source": "reconfigure", "subentry_id": controller.id}
    )
    assert result["step_id"] == "reconfigure_blind"
    result = await flows.async_configure(result["flow_id"], {"next_step_id": "contacts"})
    assert result["step_id"] == "contacts_blind"
    result = await flows.async_configure(result["flow_id"], {"lockout_position": 100})
    assert result["reason"] == "reconfigure_successful_blind"


@pytest.mark.parametrize("language", ["strings.json", *sorted(p.name for p in TRANSLATIONS.glob("*.json"))])
def test_the_translations_have_every_blind_text(language: str) -> None:
    path = TRANSLATIONS.parent / language if language == "strings.json" else TRANSLATIONS / language
    flow = json.loads(path.read_text())["config_subentries"]["shutter"]
    for part, names in (("step", STEPS), ("abort", ABORTS), ("progress", PROGRESS)):
        assert {k.removesuffix("_blind") for k in flow[part] if k.endswith("_blind")} == set(names)
    for step in STEPS:
        assert flow["step"][step].keys() == flow["step"][f"{step}_blind"].keys()
