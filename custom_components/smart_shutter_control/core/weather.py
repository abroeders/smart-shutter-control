"""Weather and safety (#6): storm and frost detection, and the rules that act on them."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from .model import Decision, Reason, ShutterContext


def cloud_coverage(attributes: dict) -> float | None:
    """The weather entity's cloud coverage in %, or None when it has none (for the view in the card, #34)."""
    try:
        value = float(attributes["cloud_coverage"])
    except (KeyError, TypeError, ValueError):
        return None
    return max(0.0, min(100.0, value))


@dataclass
class StormDetector:
    """Storm while any source is at or above its own limit, until `release` seconds after the last time.

    In the dark (#137) the release can take longer (`dark_release`) and need calmer wind: a value at or above
    a dark limit keeps a running storm alive, it never starts one. None means: as by day."""

    wind_limit: float | None = 50.0
    gust_limit: float | None = 60.0
    release: float = 900.0
    dark_release: float | None = None
    dark_wind_limit: float | None = None
    dark_gust_limit: float | None = None
    active: bool = False
    since: float | None = None
    last_exceed: float | None = None
    last_unrest: float | None = None  # last value at or above a dark limit, during a storm
    source: str | None = None
    value: float | None = None
    dark: bool = False

    def update(self, wind: float | None, gust: float | None, now: float, dark: bool = False) -> bool:
        self.dark = dark
        exceeded = None
        if gust is not None and self.gust_limit is not None and gust >= self.gust_limit:
            exceeded = ("gust", gust)
        elif wind is not None and self.wind_limit is not None and wind >= self.wind_limit:
            exceeded = ("wind", wind)
        if exceeded is not None:
            if not self.active:
                self.active, self.since = True, now
            self.last_exceed = now
            self.source, self.value = exceeded
        if self.active and self._unrest(wind, gust):
            self.last_unrest = now
        if exceeded is None and self.until is not None and now >= self.until:
            self.active, self.since, self.source, self.value = False, None, None, None
            self.last_unrest = None
        return self.active

    def _unrest(self, wind: float | None, gust: float | None) -> bool:
        pairs = ((wind, self.dark_wind_limit), (gust, self.dark_gust_limit))
        return any(value is not None and limit is not None and value >= limit for value, limit in pairs)

    @property
    def until(self) -> float | None:
        """When the storm ends if it stays calm, by the rule for daylight or dark as of the last update."""
        if not self.active or self.last_exceed is None:
            return None
        if not self.dark:
            return self.last_exceed + self.release
        calm_from = max(self.last_exceed, self.last_unrest or self.last_exceed)
        return calm_from + (self.release if self.dark_release is None else self.dark_release)


@dataclass
class FrostDetector:
    """Frost at or below the limit, until `release` seconds after the temperature rose above it."""

    limit: float = 0.0
    release: float = 3600.0
    active: bool = False
    since: float | None = None
    above_since: float | None = None

    def update(self, outdoor: float | None, now: float) -> bool:
        if outdoor is None:
            return self.active  # unknown: keep the state
        if outdoor <= self.limit:
            if not self.active:
                self.active, self.since = True, now
            self.above_since = None
        elif self.active:
            self.above_since = self.above_since or now
            if now - self.above_since >= self.release:
                self.active, self.since, self.above_since = False, None, None
        return self.active


def storm_target(
    position: int | None, mode: str, max_position: int, wanted: int | None = None, blind: bool = False
) -> int:
    """Fully open or fully closed: the end nearest to what the other rules want now (e.g. closed when the
    evening starts), else nearest to the current position; or always open / always closed. A shutter whose
    maximum position is below 100 % closes. A venetian blind always goes fully up (#131)."""
    if blind:
        return 100
    if max_position < 100 or mode == "closed":
        return 0
    if mode == "open":
        return 100
    base = wanted if wanted is not None else position
    return 100 if (base if base is not None else 0) >= 50 else 0


class StormRule:
    priority = 10
    name = "storm"
    why: tuple[str, dict] | None = None

    def __init__(self, mode_of, wanted_of=None, blind: bool = False) -> None:
        self.blind = blind
        self.mode_of = mode_of  # callable() -> nearest | open | closed
        self.wanted_of = wanted_of  # callable(ctx) -> the position the other rules want, or None

    def propose(self, ctx: ShutterContext) -> Decision | None:
        if not ctx.inputs.storm:
            self.why = ("calm", {})
            return None
        wanted = self.wanted_of(ctx) if self.wanted_of else None
        target = storm_target(ctx.position, self.mode_of(), ctx.max_position, wanted, self.blind)
        return Decision(target, Reason.STORM, final=True)


class FrostRule:
    """During frost the controller does not move the shutter (it may be frozen to the frame)."""

    priority = 11
    name = "frost"
    why: tuple[str, dict] | None = None

    def propose(self, ctx: ShutterContext) -> Decision | None:
        if not ctx.inputs.frost:
            self.why = ("no_frost", {})
            return None
        return Decision(None, Reason.FROST, final=True)


HYSTERESIS = 1.0  # °C


class TemperatureLimitRule:
    """Close above a high or below a low outdoor temperature (both optional), with a hysteresis."""

    priority = 15
    name = "temperature_limits"
    why: tuple[str, dict] | None = None

    def __init__(
        self,
        close_above: float | None,
        close_below: float | None,
        heat_slit: Callable[[], int | None] = lambda: None,
    ) -> None:
        self.close_above = close_above
        self.close_below = close_below
        self.heat_slit = heat_slit  # the slit as a module position (#127)
        self.state: str | None = None  # heat_limit, cold_limit or None

    def propose(self, ctx: ShutterContext) -> Decision | None:
        t = ctx.inputs.outdoor
        if t is not None:
            above, below = self.close_above, self.close_below
            if above is not None and (
                t > above or (self.state == Reason.HEAT_LIMIT and t > above - HYSTERESIS)
            ):
                self.state = Reason.HEAT_LIMIT
            elif below is not None and (
                t < below or (self.state == Reason.COLD_LIMIT and t < below + HYSTERESIS)
            ):
                self.state = Reason.COLD_LIMIT
            else:
                self.state = None
        if self.state is None:
            self.why = ("within_limits", {"outdoor": t, "above": self.close_above, "below": self.close_below})
            return None
        module = self.heat_slit() if self.state == Reason.HEAT_LIMIT else None
        return Decision(0, self.state, final=True, module=module)
