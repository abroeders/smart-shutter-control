"""Limits that apply to every automatic position, whatever rule asked for it."""

from __future__ import annotations


class PositionLimiter:
    """Never above the maximum position and never below the minimum position (#127); in a storm only fully
    open or fully closed (#6). The effective minimum is never above the maximum."""

    def limit(self, target: int, max_position: int, storm: bool = False, min_position: int = 0) -> int:
        target = max(0, min(100, int(round(target))))
        if storm:
            if max_position < 100:
                return 0
            return 100 if target >= 50 else 0
        highest = max(0, min(100, max_position))
        lowest = max(0, min(highest, min_position))
        return max(lowest, min(target, highest))
