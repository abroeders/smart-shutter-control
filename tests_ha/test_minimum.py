"""Minimum position, the night phase closing first and the reference run (#127)."""

from homeassistant.core import HomeAssistant

from custom_components.smart_shutter_control.core.rules import RuleChain

from .conftest import LIVING, add_shutter, mock_moves, setup_base
from .test_control import FixedRule, entity


def at(hass: HomeAssistant, position: int) -> None:
    hass.states.async_set(
        LIVING, "open" if position else "closed", {"current_position": position, "supported_features": 15}
    )


async def test_automatic_control_stays_at_the_minimum(hass: HomeAssistant, covers) -> None:
    entry = await setup_base(hass)
    await add_shutter(hass, entry, LIVING, min_position=25)
    calls = mock_moves(hass)
    controller = next(iter(entry.runtime_data.shutters.values()))
    controller.chain = RuleChain([FixedRule(0)])
    controller.last_target = None
    await entry.runtime_data.async_tick()
    assert calls[-1].data["position"] == 25  # not closed

    number = entity(hass, entry, "number", "min_position")
    await hass.services.async_call("number", "set_value", {"entity_id": number, "value": 10}, blocking=True)
    assert controller.min_position == 10
    cover = hass.data["entity_components"]["cover"].get_entity(entity(hass, entry, "cover", "shutter"))
    await cover.async_set_cover_position(position=0)
    assert calls[-1].data["position"] == 0  # by hand it may go lower


async def test_night_closes_first_then_moves_to_the_minimum(hass: HomeAssistant, covers, freezer) -> None:
    freezer.move_to("2026-11-18 01:00:00+01:00")
    await hass.config.async_set_time_zone("Europe/Amsterdam")
    entry = await setup_base(hass)
    await add_shutter(hass, entry, LIVING, min_position=25)
    calls = mock_moves(hass)
    controller = next(iter(entry.runtime_data.shutters.values()))
    controller.last_target = None
    await entry.runtime_data.async_tick()
    assert [(c.service, c.data["position"]) for c in calls] == [("close_cover", 0)]
    assert controller.detour is not None  # waiting for the closed end

    at(hass, 0)  # the cover reports the end
    await hass.async_block_till_done()
    assert calls[-1].service == "set_cover_position" and calls[-1].data["position"] == 25
    assert controller.detour is None and controller.ends.count == 1  # the end reset it, the move to 25 counts


async def test_night_goes_straight_when_already_closed(hass: HomeAssistant, covers, freezer) -> None:
    freezer.move_to("2026-11-18 01:00:00+01:00")
    await hass.config.async_set_time_zone("Europe/Amsterdam")
    at(hass, 0)
    entry = await setup_base(hass)
    await add_shutter(hass, entry, LIVING, min_position=25)
    calls = mock_moves(hass)
    controller = next(iter(entry.runtime_data.shutters.values()))
    controller.last_target = None
    await entry.runtime_data.async_tick()
    assert [(c.service, c.data["position"]) for c in calls] == [("set_cover_position", 25)]


async def test_reference_run_after_the_set_number_of_moves(hass: HomeAssistant, covers, freezer) -> None:
    freezer.move_to("2026-11-18 12:00:00+01:00")
    await hass.config.async_set_time_zone("Europe/Amsterdam")
    entry = await setup_base(hass)
    await add_shutter(hass, entry, LIVING, reference_moves=2)
    calls = mock_moves(hass)
    controller = next(iter(entry.runtime_data.shutters.values()))
    for target in (60, 50):
        controller.chain = RuleChain([FixedRule(target)])
        await entry.runtime_data.async_tick()
        at(hass, target)
        await hass.async_block_till_done()
    assert controller.ends.count == 2 and calls[-1].data["position"] == 50

    controller.chain = RuleChain([FixedRule(40)])
    await entry.runtime_data.async_tick()
    assert calls[-1].service == "close_cover"  # the nearest end first: 50 -> 0 -> 40
    at(hass, 0)
    await hass.async_block_till_done()
    assert calls[-1].data["position"] == 40 and controller.ends.count == 1  # the move to 40 counts
    assert not controller.detour


async def test_reference_run_off_with_zero(hass: HomeAssistant, covers, freezer) -> None:
    freezer.move_to("2026-11-18 12:00:00+01:00")
    await hass.config.async_set_time_zone("Europe/Amsterdam")
    entry = await setup_base(hass)
    await add_shutter(hass, entry, LIVING, reference_moves=0)
    calls = mock_moves(hass)
    controller = next(iter(entry.runtime_data.shutters.values()))
    for target in (60, 50, 40, 30, 20, 10):
        controller.chain = RuleChain([FixedRule(target)])
        await entry.runtime_data.async_tick()
        at(hass, target)
        await hass.async_block_till_done()
    assert {c.service for c in calls} == {"set_cover_position"}
