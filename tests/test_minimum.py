"""Minimum position, night position and the slit in the heat (#127)."""

from zoneinfo import ZoneInfo

from core.daily import SleepIn
from core.heat import SunSettings
from core.limits import PositionLimiter
from core.manual import ManualPause
from core.model import Inputs, Kind, ShutterConfig, ShutterContext
from core.rule_factory import build_rules
from core.rules import RuleChain
from core.schedule import DaySchedule, HolidayCalendar, SunTimes, merged

TZ = ZoneInfo("Europe/Amsterdam")
lim = PositionLimiter()


def test_minimum_raises_a_lower_target_and_the_maximum_wins_over_it():
    assert lim.limit(0, 100, min_position=25) == 25
    assert lim.limit(60, 100, min_position=25) == 60
    assert lim.limit(0, 80, min_position=25) == 25
    assert lim.limit(0, 20, min_position=25) == 20  # the effective minimum is not above the maximum
    assert lim.limit(100, 80, min_position=25) == 80


def test_a_storm_ignores_the_minimum():
    assert lim.limit(0, 100, storm=True, min_position=25) == 0
    assert lim.limit(90, 100, storm=True, min_position=25) == 100


def test_default_minimum_changes_nothing():
    assert [lim.limit(t, 100) for t in (0, 30, 100)] == [0, 30, 100]


def built(values=None, heat_slit=lambda: None, close_above=None):
    schedule_values = merged(None, values)
    schedule = DaySchedule(schedule_values, SunTimes(52.0, 5.0), HolidayCalendar(), TZ)
    return build_rules(
        schedule, schedule_values, SunSettings(), SleepIn(), ManualPause(), lambda: 20,
        lambda ctx: None, close_above=close_above, heat_slit=heat_slit,
    )  # fmt: skip


def night(**kwargs):
    # epoch 0 is 01:00 in Amsterdam: the night phase
    return ShutterContext(ShutterConfig("cover.a", 180), Inputs(now=0, **kwargs), 100, 100)


def test_night_is_closed_by_default():
    decision = built().chain.decide(night())
    assert decision.position == 0 and decision.module is None


def test_night_position_is_a_percentage():
    decision = built({"night_position": 25}).chain.decide(night())
    assert decision.position == 25 and decision.module is None


def test_night_slit_sends_the_slit_module_and_ignores_the_percentage():
    decision = built({"night_position": 25, "night_slit": True}).chain.decide(night())
    assert decision.position == 0 and decision.module == 20


def test_winter_closed_all_day_stays_closed_with_a_night_position():
    rules = built({"night_position": 25, "winter_closed_below": -5})
    assert rules.chain.decide(night(winter=True, outdoor=-10)).position == 0


def test_heat_limit_goes_to_the_slit_only_when_chosen():
    plain = built(close_above=30).chain.decide(night(outdoor=31))
    assert plain.reason == "heat_limit" and plain.module is None
    slit = built(close_above=30, heat_slit=lambda: 20).chain.decide(night(outdoor=31))
    assert slit.reason == "heat_limit" and slit.position == 0 and slit.module == 20


def test_the_cold_limit_stays_closed():
    rules = built(close_above=30, heat_slit=lambda: 20)
    rules.chain.rules[3].close_below = 0
    decision = rules.chain.decide(night(outdoor=-3))
    assert decision.reason == "cold_limit" and decision.module is None


class Cap:
    priority = 40

    def __init__(self, position, module=None):
        self.position, self.module = position, module

    def propose(self, ctx):
        from core.model import Decision

        return Decision(self.position, "sun", Kind.CAP, module=self.module)


def test_a_heat_cap_keeps_its_slit_module():
    class Target(Cap):
        priority = 60

        def propose(self, ctx):
            from core.model import Decision

            return Decision(60, "schedule")

    decision = RuleChain([Cap(0, 20), Target(0)]).decide(night())
    assert decision.position == 0 and decision.module == 20 and decision.reason == "sun"
