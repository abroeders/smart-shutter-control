"""Visits to the ends (#127): when a shutter has not touched a limit switch for a number of moves, and
which end is the shortest detour. No Home Assistant imports.

The module corrects its position estimate only at a limit switch, so every move to an intermediate position
adds a little error. Counting the moves and visiting an end now and then keeps the estimate, and with it the
calibration, from drifting.
"""

from __future__ import annotations

from collections.abc import Collection
from dataclasses import dataclass
from typing import Any

CLOSED_END = 0
OPEN_END = 100


@dataclass
class EndCounter:
    """The position commands since the shutter last reached an end."""

    count: int = 0
    on_change: Any = None  # called after every change, to store it

    def moved(self) -> None:
        """A position command that is not an end command."""
        self.count += 1
        self._changed()

    def reached_end(self) -> None:
        if self.count:
            self.count = 0
            self._changed()

    def due(self, limit: int) -> bool:
        """Whether the next move should first go to an end; a limit of 0 switches this off."""
        return limit > 0 and self.count >= limit

    def _changed(self) -> None:
        if self.on_change:
            self.on_change()

    def to_dict(self) -> dict[str, int]:
        return {"count": self.count}

    @classmethod
    def from_dict(cls, data: dict[str, Any] | None) -> EndCounter:
        try:
            return cls(max(0, int((data or {}).get("count", 0))))
        except (TypeError, ValueError):
            return cls()


def allowed_ends(max_position: int, closed_allowed: bool = True) -> frozenset[int]:
    """The ends a reference run may use: not the open end below a maximum position (something may block the
    shutter there), not the closed end while a contact holds a floor (a door is open)."""
    ends = set()
    if closed_allowed:
        ends.add(CLOSED_END)
    if max_position >= 100:
        ends.add(OPEN_END)
    return frozenset(ends)


def choose_end(current: int | None, target: int, allowed: Collection[int]) -> int | None:
    """The allowed end with the shortest route current -> end -> target; the closed end when equal.

    None when no end is allowed. Without a current position only the way from the end to the target counts."""
    start = target if current is None else current
    routes = [(abs(start - end) + abs(end - target), end) for end in sorted(allowed)]
    return min(routes)[1] if routes else None
