"""Venetian blinds (#131): the slat step, the storm and manual detection."""

from core.limits import PositionLimiter
from core.manual import SLAT_SETTLE, ManualDetector
from core.model import Reason
from core.slats import SlatState, SlatStatus, step_wanted
from core.weather import storm_target


def test_a_blind_goes_fully_up_in_a_storm() -> None:
    for mode in ("nearest", "open", "closed"):
        for maximum in (100, 80):
            assert storm_target(10, mode, maximum, wanted=0, blind=True) == 100
    assert storm_target(10, "nearest", 80) == 0  # a roller shutter is unchanged
    assert PositionLimiter().limit(100, 80, storm=True, blind=True) == 100
    assert PositionLimiter().limit(100, 80, storm=True) == 0


def test_step_only_after_a_protection_move_down() -> None:
    assert step_wanted(Reason.SUN, 100, 30)
    assert step_wanted(Reason.GLARE, 100, 30)
    assert not step_wanted(Reason.SCHEDULE, 100, 30)
    assert not step_wanted(Reason.SUN, 10, 30)
    assert not step_wanted(Reason.SUN, None, 30)


def test_state_holds_the_blind_where_the_step_left_it() -> None:
    state = SlatState()
    state.order(("real", 30))
    assert state.status is SlatStatus.PENDING and not state.holds(("real", 30), 30)
    state.done(30, until=20.0)
    state.observe(34, 10.0)
    state.observe(60, 30.0)  # too late: not the step's doing
    assert state.holds(("real", 30), 34) and state.holds(("real", 30), 30)
    assert not state.holds(("real", 30), 60) and not state.holds(("real", 50), 34)
    assert SlatState.from_dict(state.to_dict()).holds(("real", 30), 34)
    state.moved()
    assert state.status is SlatStatus.NONE


def test_a_pending_step_survives_a_retry_but_not_a_restart() -> None:
    state = SlatState()
    state.order(("real", 30))
    state.moved()
    assert state.status is SlatStatus.PENDING
    assert SlatState.from_dict(state.to_dict()).status is SlatStatus.NONE


def test_the_short_move_is_not_manual() -> None:
    detector = ManualDetector()
    detector.observe(30, False, 0.0)
    detector.expect_slat(100.0, 2.5)
    assert not detector.observe(30, True, 101.0)
    assert not detector.observe(34, False, 103.0)
    assert detector.observe(50, None, 103.0 + SLAT_SETTLE)  # later moves are manual again


def test_a_move_down_during_the_step_is_manual() -> None:
    detector = ManualDetector()
    detector.observe(30, None, 0.0)
    detector.expect_slat(100.0, 2.5)
    assert detector.observe(10, None, 101.0)
