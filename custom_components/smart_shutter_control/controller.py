"""One shutter: decides with the rule chain, limits, calibrates and moves through the adapter."""

from __future__ import annotations

import asyncio
import logging
import time
from collections.abc import Callable
from dataclasses import replace
from datetime import UTC, datetime
from typing import Any

from homeassistant.config_entries import ConfigSubentry
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers import issue_registry as ir
from homeassistant.util import dt as dt_util

from . import units
from .adapter import CoverAdapter
from .const import CONF_HORIZON, DOMAIN
from .core.arrival import ArrivalCheck, State, Verdict
from .core.calibration import Calibration, PositionMemory, RollerCalibration
from .core.contacts import Floor, OpeningGuard, Target, raise_to
from .core.daily import SleepIn
from .core.ends import EndCounter, allowed_ends, choose_end
from .core.heat import SunSettings
from .core.horizon import Horizon
from .core.light_gate import GatedSchedule, GateSettings, GateState
from .core.limits import PositionLimiter
from .core.lock import Lock, LockMode
from .core.manual import SETTLE, ManualDetector, ManualPause, matches
from .core.model import Decision, Direction, Inputs, Reason, ShutterContext
from .core.presence import ScheduleShift
from .core.rule_factory import build_rules
from .core.rules import RuleChain
from .core.schedule import DaySchedule, HolidayCalendar, Phase, SunTimes, Transition, merged, overridden
from .core.slats import SlatMode, SlatState, SlatStatus, situation
from .core.sun import SunPosition, WindowGeometry
from .core.sunny import ClearSkyReference, LuxBaseline, SunnyDetector
from .shutter_settings import ShutterSettings
from .storage import RuntimeStore, StoredSetting

_LOGGER = logging.getLogger(__name__)

KEY_AUTOMATIC = "automatic"
KEY_CLEAR_SKY_LUX = "clear_sky_lux"
KEY_MAX_POSITION = "max_position"
KEY_MIN_POSITION = "min_position"
KEY_ENDS = "ends"  # moves since the shutter last reached an end (#127)
KEY_HEAT_PROTECTION = "heat_protection"
KEY_SHADING_POSITION = "shading_position"
KEY_GLARE_PROTECTION = "glare_protection"
KEY_GLARE_POSITION = "glare_position"
KEY_GLARE_FROM = "glare_from"
KEY_SLEEP_IN = "sleep_in"
KEY_LIGHT_GATE = "light_gate"
KEY_PAUSE = "pause"
KEY_LOCK = "lock"  # set by an automation (#52)
KEY_POSITION = "position"  # the last command and direction (#75)
KEY_SLATS = "slats"  # where the slat step left a venetian blind (#131)
SLAT_REPORT = 10.0  # s: a late report of where a slat step left the blind (#131)


class ShutterController:
    # settings that are entities: stored per shutter, the subentry's value until a user changes it
    automatic = StoredSetting(KEY_AUTOMATIC, bool, lambda c: True)
    max_position = StoredSetting(KEY_MAX_POSITION, int, lambda c: c.settings.max_position)
    min_position = StoredSetting(KEY_MIN_POSITION, int, lambda c: c.settings.min_position)
    heat_protection = StoredSetting(KEY_HEAT_PROTECTION, bool, lambda c: c.settings.heat_protection)
    shading_position = StoredSetting(KEY_SHADING_POSITION, int, lambda c: c.settings.shading_position)
    glare_protection = StoredSetting(KEY_GLARE_PROTECTION, bool, lambda c: c.settings.glare_protection)
    glare_position = StoredSetting(KEY_GLARE_POSITION, int, lambda c: c.settings.glare_position)
    glare_from = StoredSetting(KEY_GLARE_FROM, int, lambda c: c.settings.glare_from)  # % of the clear sky

    def __init__(
        self,
        hass: HomeAssistant,
        subentry: ConfigSubentry,
        store: RuntimeStore,
        calibration: Calibration | None = None,
        sun: SunSettings | None = None,
        base_schedule: dict | None = None,
        calendar: HolidayCalendar | None = None,
        safety: dict | None = None,
        shift: Callable[[str], ScheduleShift] | None = None,
        base_lux: Callable[[], tuple[float | None, bool]] | None = None,
    ) -> None:
        self.hass = hass
        self.id = subentry.subentry_id
        self.title = subentry.title
        self.subentry_data = dict(subentry.data)  # written back when a horizon point is recorded (#54)
        self.settings = settings = ShutterSettings.from_data(subentry.data)
        self.config = settings.config
        self.store = store
        self.limiter = PositionLimiter()
        self.calibration: Calibration = calibration or RollerCalibration.from_data(settings.calibration)
        self.adapter = CoverAdapter(hass, self.config.cover, settings.motor_power)
        self.adapter.on_send = self._on_send
        self.memory = PositionMemory.from_dict(store.get(self.id, KEY_POSITION))
        self.memory.observe(self.adapter.module_position())
        self.memory.on_change = self._save_position
        self.decision = Decision(None, Reason.IDLE)
        self.paused = False  # while the calibration assistant moves the shutter
        self.paused_all = False  # automatic control of the whole integration is off (#53)

        # schedule (#4): the base schedule with this shutter's overrides
        self.schedule_values = merged(base_schedule, settings.schedule_overrides)
        if settings.blind:  # a venetian blind has no slit (#131)
            self.schedule_values.update(slit_phase=False, night_slit=False)
        self.base_lux = base_lux or (lambda: (None, False))
        plain = DaySchedule(
            self.schedule_values,
            SunTimes(hass.config.latitude, hass.config.longitude),
            calendar or HolidayCalendar(),
            dt_util.get_default_time_zone(),  # not ZoneInfo(...): that can read from disk (#87)
            (lambda: shift(self.id)) if shift else None,  # random shifts on holiday (#51)
        )
        # daylight gate (#121): the morning, dusk and closing wait for the light level
        self.schedule = GatedSchedule(
            plain,
            GateSettings.from_values(self.schedule_values),
            lambda: self._light()[0],
            lambda: self._light()[1],
            store.get(self.id, KEY_LIGHT_GATE),
        )
        self.schedule.on_change = self._save_light_gate
        stored_sleep = store.get(self.id, KEY_SLEEP_IN) or {}
        self.sleep_in = SleepIn(bool(stored_sleep.get("armed")), float(stored_sleep.get("armed_at", 0.0)))
        self.sleep_in.on_change = self._save_sleep_in
        # manual operation (#5)
        self.detector = ManualDetector(settings.travel_time)
        self.arrival = ArrivalCheck(settings.travel_time)  # (#48)
        self._checking = False
        self.detector.observe(self.adapter.module_position(), self._motor_running(), time.time())
        self.pause = ManualPause.from_dict(store.get(self.id, KEY_PAUSE))
        self.lock = Lock.from_dict(store.get(self.id, KEY_LOCK))
        self._check_lock(time.time())  # an expired lock is dropped at start
        safety = safety or {}
        self.rules = build_rules(
            self.schedule,
            self.schedule_values,
            settings.sun(sun or SunSettings()),
            self.sleep_in,
            self.pause,
            self.slit_module,
            self._wanted_without_storm,
            safety.get("close_above"),
            safety.get("close_below"),
            self.lock,
            self._heat_slit,
            settings.blind,
        )
        self.chain: RuleChain = self.rules.chain
        # window and door contacts (#49)
        self.contacts = (settings.opened_contact, settings.tilted_contact)
        self.guard = OpeningGuard(settings.lockout_position, settings.ventilation_position)
        self.floor_entry: dict | None = None  # the contacts' line in the decision trace
        self.on_manual: Callable[[], None] | None = None
        self.storm = False  # the last evaluation was in a storm
        # reference run (#127): count the moves, visit an end now and then
        self.ends = EndCounter.from_dict(store.get(self.id, KEY_ENDS))
        self.ends.on_change = self._save_ends
        self.detour: Target | None = None  # the target to go to once the end of a reference run is reached
        self.detour_end: int | None = None
        self.last_target: tuple[str, int] | None = None  # what was last sent: ("real" | "module", value)
        # slat step of a venetian blind (#131)
        self.slats = SlatState.from_dict(store.get(self.id, KEY_SLATS))
        self.slats.on_change = self._save_slats
        self._slat_task: asyncio.Task | None = None
        self._slat_superseded = asyncio.Event()

    def set_automatic(self, on: bool) -> None:
        self.automatic = on
        if on:
            self.resume()

    def set_sleep_in(self, on: bool) -> None:
        self.sleep_in.arm(on, time.time())

    def _light(self) -> tuple[float | None, bool]:
        """The light level for the gate and whether there is a sensor: this shutter's own, else the base's."""
        own = self.schedule_values.get("light_sensor")
        if not own:
            return self.base_lux()
        state = self.hass.states.get(own)
        try:
            return (float(state.state) if state else None), True
        except ValueError:
            return None, True

    def _save_light_gate(self) -> None:
        self.store.set(self.id, KEY_LIGHT_GATE, self.schedule.to_dict())

    def light_gate(self) -> dict[str, Any]:
        """For the schedule sensor: the state of the daylight gate."""
        now = datetime.now(UTC)
        state = self.schedule.state(now)
        out: dict[str, Any] = {"light_gate": state.value}
        if state is not GateState.OFF:
            out["light_level"] = self.schedule.last_lux
            out["light_released"] = {k: v.isoformat() for k, v in self.schedule.released.items()}
        return out

    def _save_sleep_in(self) -> None:
        self.store.set(
            self.id, KEY_SLEEP_IN, {"armed": self.sleep_in.armed, "armed_at": self.sleep_in.armed_at}
        )

    def _save_position(self) -> None:
        self.store.set(self.id, KEY_POSITION, self.memory.to_dict())

    def _save_ends(self) -> None:
        self.store.set(self.id, KEY_ENDS, self.ends.to_dict())

    def _heat_slit(self) -> int | None:
        """The slit as a module position when *closed* means the slit in the heat (#127)."""
        slit = self.settings.heat_closed == "slit" and not self.settings.blind
        return self.slit_module() if slit else None

    def _save_slats(self) -> None:
        self.store.set(self.id, KEY_SLATS, self.slats.to_dict())

    def _save_pause(self) -> None:
        self.store.set(self.id, KEY_PAUSE, self.pause.to_dict())

    def set_lock(self, mode: LockMode | str, duration_s: float | None = None) -> None:
        """Hold or force the shutter (#52); `none` ends the lock. The next evaluation applies it."""
        self.lock.set(mode, time.time(), duration_s)
        self.last_target = None
        self.store.set(self.id, KEY_LOCK, self.lock.to_dict())

    def end_lock(self) -> None:
        if self.lock.on:
            self.set_lock(LockMode.NONE)

    def _check_lock(self, now: float) -> None:
        """End an expired lock (also while automatic control is off): stored, and the wanted position is
        sent again at the next evaluation."""
        if self.lock.on and not self.lock.still(now):
            self.set_lock(LockMode.NONE)

    # --- facade light sensor (sun source: light sensors) ---------------------------------------------
    facade_light: str | None = None
    facade: SunnyDetector | None = None

    def use_facade(self, threshold: float, baseline: LuxBaseline) -> None:
        """Let this shutter's own light sensor decide whether it is sunny (only with the light source)."""
        self.facade_light = self.settings.facade_light
        if self.facade_light:
            stored = self.store.get(self.id, KEY_CLEAR_SKY_LUX)
            self.facade = SunnyDetector(ClearSkyReference.from_dict(stored), threshold, baseline=baseline)

    def facade_lux(self) -> float | None:
        state = self.hass.states.get(self.facade_light) if self.facade_light else None
        try:
            return float(state.state) if state else None
        except ValueError:
            return None

    def _with_facade(self, inputs: Inputs, weather: str | None = None) -> Inputs:
        if self.facade is None or inputs.sun is None:
            return inputs
        lux = self.facade_lux()
        sunny = self.facade.update(inputs.sun, lux, weather, inputs.now)
        if lux is not None:
            self.store.set(self.id, KEY_CLEAR_SKY_LUX, self.facade.reference.to_dict())
        return replace(inputs, sunny=sunny, sun_factor=self.facade.factor)

    def room_temperature(self) -> float | None:
        """In °C, whatever the sensor's unit (#64)."""
        entity_id = self.config.room_temperature
        return units.temperature(self.hass.states.get(entity_id) if entity_id else None)

    def slit_module(self) -> int:
        """Module position of the slit: from the calibration, else the schedule's setting."""
        slit = self.calibration.slit(Direction.UP)
        return int(slit if slit is not None else self.schedule_values["slit_module"])

    def overrides(self) -> list[str]:
        return overridden(self.settings.schedule_overrides)

    # --- position ---------------------------------------------------------------------------------
    def _motor_running(self) -> bool | None:
        return self.adapter.motor_running(self.arrival.deadline)

    def observe(self) -> None:
        """The physical cover or its power sensor reported."""
        module = self.adapter.module_position()
        self.memory.observe(module)
        if module in (0, 100):
            self.ends.reached_end()  # whoever sent it: the module corrected its estimate at the limit
        now = time.time()
        self.slats.observe(module, now)
        if self.detector.observe(module, self._motor_running(), now):
            self._manual(now, "switch")

    async def async_expire_motor(self) -> None:
        """The power reading went stale without a new event: take it as a report that the motor stopped."""
        if self.detector.motor and self._motor_running() is False:
            self.observe()
            await self.async_continue()

    def _on_send(self, module: int, before: int | None, automatic: bool) -> None:
        self._slat_superseded.set()  # a command takes over from a short move up
        up = before is not None and module > before
        self.slats.moved(opens=up and self.settings.slats.mode is SlatMode.SHORT)
        self.detector.sent(module, before, time.time())
        if not self.paused:  # the calibration assistant checks its own moves
            self.arrival.sent(module, time.time())
        if not automatic:
            self._manual(time.time(), "entity")

    def _wanted_without_storm(self, ctx: ShutterContext) -> int | None:
        """The real position the other rules want now (the slit counts as closed), for the storm's end."""
        decision = self.chain.decide(ctx, skip=self.rules.storm)
        if decision.module is not None:
            return 0
        return decision.position

    def _manual(self, now: float, source: str) -> None:
        """Someone moved the shutter: end sleep-in, pause automatic control (unless the mode is ignore)."""
        if self.sleep_in.armed:
            self.sleep_in.arm(False, now)
        self.end_lock()  # a manual action ends a lock (#52)
        if source == "switch":  # moved by someone else: whatever we sent is no longer the goal
            self.arrival.cancel()
            self.memory.forget_sent()
        mode = str(self.schedule_values["manual_mode"])
        duration = float(self.schedule_values["manual_duration"])
        self.pause.start(now, mode, duration, str(self.rules.schedule.phase(now)), source)
        self.last_target = None  # whatever ends the pause sends the wanted position again
        self.detour = None  # an interrupted reference run does not count (#127)
        self._slat_superseded.set()
        self.slats.drop()
        self._save_pause()
        if self.on_manual is not None:
            self.on_manual()

    def resume(self) -> None:
        """End a manual pause; the next evaluation moves the shutter to the wanted position."""
        self.pause.end()
        self.last_target = None
        self._save_pause()

    def resume_all(self) -> None:
        """The button *Resume automatic control*: end the manual pause and a lock (#52)."""
        self.end_lock()
        self.resume()

    def direction(self) -> Direction:
        return self.memory.current(self.adapter.module_position())

    def position(self) -> int | None:
        """Real position of the shutter (calibrated)."""
        return self.memory.real(self.adapter.module_position(), self.calibration)

    def phase(self, now: float | None = None) -> Phase:
        return self.rules.schedule.phase(time.time() if now is None else now)

    def next_change(self):
        return self.schedule.next_change(datetime.now(UTC))

    def next_changes(self, count: int) -> list[Transition]:
        """The next `count` phase changes of the schedule."""
        changes: list[Transition] = []
        at = datetime.now(UTC)
        while len(changes) < count and (change := self.schedule.next_change(at)) is not None:
            changes.append(change)
            at = change.at
        return changes

    def target_of(self, phase: Phase) -> int | str:
        return "slit" if phase is Phase.SLIT else self.schedule.target(phase)

    def moving(self) -> str | None:
        """opening or closing while the physical cover moves (its state, else the motor power)."""
        state = self.hass.states.get(self.config.cover)
        if state is not None and state.state in ("opening", "closing"):
            return state.state
        if self._motor_running():
            return "opening" if self.direction() is Direction.UP else "closing"
        return None

    def _module_target(self, position: int) -> tuple[int, Direction]:
        current = self.position()
        direction = Direction.UP if current is None or position >= current else Direction.DOWN
        return self.calibration.to_module(position, direction), direction

    async def _move(self, position: int, automatic: bool) -> None:
        module, direction = self._module_target(position)
        self.memory.command(module, position, direction, self.adapter.module_position())
        if position not in (0, 100):
            self.ends.moved()
        await self.adapter.async_move(module, automatic=automatic)

    async def _move_module(self, module: int) -> None:
        current = self.adapter.module_position()
        if current is not None and module != current:
            self.memory.command(module, None, Direction.UP if module > current else Direction.DOWN, current)
            self.ends.moved()
        await self.adapter.async_move(module, automatic=True)

    # --- control ----------------------------------------------------------------------------------
    def _context(self, inputs: Inputs) -> ShutterContext:
        return ShutterContext(
            self.config,
            inputs,
            self.position(),
            self.max_position,
            room=self.room_temperature(),
            heat_protection=self.heat_protection,
            shading_position=self.shading_position,
            glare_protection=self.glare_protection,
            glare_position=self.glare_position,
            glare_from=self.glare_from / 100,
        )

    def _limited(self, decision: Decision, storm: bool) -> tuple[str, int] | None:
        forced = decision.reason == Reason.LOCKED  # force_open/closed: explicit orders (#52)
        lowest = 0 if forced else self.min_position
        if decision.module is not None:
            if lowest > 0 and not storm:  # the slit is real 0 %: with a minimum, that is the minimum
                return ("real", self.limiter.limit(0, self.max_position, False, lowest))
            return ("module", decision.module)
        if decision.position is None:
            return None
        highest = 100 if forced else self.max_position  # force_open: fully (#52)
        blind = self.settings.blind
        return ("real", self.limiter.limit(decision.position, highest, storm, lowest, blind))

    def _there(self, target: tuple[str, int]) -> bool:
        kind, value = target
        if kind == "module":
            module = self.adapter.module_position()
            return module is not None and abs(module - value) <= 1
        return matches(self.position(), value) or self.slats.holds(target, self.adapter.module_position())

    def window(self) -> WindowGeometry:
        c = self.config
        return WindowGeometry(c.azimuth, c.tilt, c.min_elevation, c.max_elevation, c.horizon)

    def horizon_with(self, sun: SunPosition) -> Horizon:
        """The horizon with a point where the sun leaves the window now (just above it: off at once)."""
        return self.config.horizon.with_point(sun.azimuth, sun.elevation + 0.1)

    def set_horizon(self, horizon: Horizon) -> None:
        self.config = replace(self.config, horizon=horizon)
        self.subentry_data[CONF_HORIZON] = horizon.as_data()

    # --- arrival (#48) ---------------------------------------------------------------------------------
    @property
    def stuck(self) -> bool:
        return self.arrival.state is State.STUCK

    async def async_check_arrival(self) -> None:
        """When a command is due: ask the module where it is; send once more, or report the shutter stuck."""
        now = time.time()
        if self._checking or not self.arrival.due(self._motor_running(), now):
            return
        if self.detector.settling(now):  # stopped short: a late report may still come (#108)
            return  # the coordinator checks again when the settle time is over
        self._checking = True
        try:
            await self.adapter.async_refresh()  # not every module reports by itself (#42)
            self.observe()  # the refreshed report may itself be manual
            if not self.arrival.active:
                return
            now = time.time()
            if self.detector.check(now):  # someone stopped the move halfway (#108)
                self._manual(now, "switch")
                return
            position = self.adapter.module_position()
            verdict = self.arrival.judge(position)
            if verdict is Verdict.ARRIVED:
                ir.async_delete_issue(self.hass, DOMAIN, self.issue_id)
                self._start_slat_step()
            elif verdict is Verdict.RETRY:
                command = self.adapter.last_command
                assert self.arrival.target is not None  # a command is only awaited after `sent`
                _LOGGER.info(
                    "%s did not reach %s %% (at %s %%): sending it again",
                    self.title,
                    self.arrival.target,
                    position,
                )
                await self.adapter.async_move(
                    self.arrival.target, automatic=command.automatic if command else True
                )
            else:
                self.slats.drop()
                _LOGGER.warning(
                    "%s did not reach %s %% (at %s %%)", self.title, self.arrival.target, position
                )
                ir.async_create_issue(
                    self.hass,
                    DOMAIN,
                    self.issue_id,
                    is_fixable=False,
                    severity=ir.IssueSeverity.WARNING,
                    translation_key="stuck",
                    translation_placeholders={
                        "name": self.title,
                        "target": str(self.arrival.target),
                        "position": "?" if position is None else str(position),
                    },
                )
        finally:
            self._checking = False

    @property
    def issue_id(self) -> str:
        return f"stuck_{self.id}"

    def trace(self) -> list[dict]:
        """What every rule said in the last decision (#56); empty while automatic control is off."""
        if not self.automatic or self.paused or self.paused_all:
            return []
        entries = [entry.as_dict() for entry in self.chain.last_trace]
        return [self.floor_entry, *entries] if self.floor_entry else entries

    async def async_evaluate(
        self, inputs: Inputs, storm: bool = False, weather: str | None = None, paused: bool = False
    ) -> Decision:
        """`paused`: automatic control of the whole integration is off (#53), storm included."""
        self.observe()  # a report not handled yet must not count as manual after this decision
        await self.async_continue()
        if self._read_contacts(inputs.now) and self.pause.on:
            self.resume()  # a door that opens ends a manual pause: the shutter goes up (#49)
        self.storm = inputs.storm
        self.paused_all = paused
        self._check_lock(inputs.now)
        if self.paused or paused:
            self.arrival.cancel()
        if not self.automatic or self.paused or paused:
            reason = Reason.CALIBRATING if self.paused else Reason.PAUSED if paused else Reason.OFF
            self.slats.drop()
            self.decision = Decision(None, reason)
            return self.decision
        inputs = self._with_facade(inputs, weather)
        ctx = self._context(inputs)
        if self.pause.on and self.detector.at_rest(inputs.now):
            # moved by hand to where automatic control wants it: resume (#5)
            wanted = self._limited(self.chain.decide(ctx, skip=self.rules.pause), storm)
            if wanted is not None and self._there(wanted):
                self.resume()
                self.last_target = wanted
                # the slats are left as they are: no step until the situation wants another opening
                self.slats.assume(self._opening(self.chain.decide(ctx).reason, inputs.now) or 0)
        storm = storm or inputs.storm
        decision = self.chain.decide(ctx)
        target = self._limited(decision, storm)
        decision, target = self._with_floor(decision, target, storm, inputs.now)
        if target is None:
            self.slats.cancel()  # frost, a lock or a pause: no step later either
            self.decision = decision
            return decision
        slit = decision.module if target[0] == "module" else None
        decision = Decision(target[1] if target[0] == "real" else 0, decision.reason, module=slit)
        sent = False
        if target != self.last_target:
            self.last_target = target
            self.detour = None  # a new target replaces a reference run that was under way
            sent = not self._there(target)
            if sent and not await self._start_reference_run(target, decision, inputs.now):
                await self._send(target)
        await self._plan_slat_step(target, decision.reason, inputs.now, sent)
        self.decision = decision
        return decision

    # --- reference run (#127) -----------------------------------------------------------------------
    async def _send(self, target: Target) -> None:
        if target[0] == "module":
            await self._move_module(target[1])
        else:
            await self._move(target[1], automatic=True)

    def _reference_end(self, target: Target, decision: Decision, now: float) -> int | None:
        """The end to visit before moving to the target: always the closed end when the night phase moves
        the shutter above 0 %, else the shortest route after enough moves without an end."""
        if self.storm or decision.reason in (Reason.LOCKED, Reason.STORM, Reason.FROST):
            return None
        kind, value = target
        if kind == "real" and value in (0, 100):
            return None  # the move itself reaches an end
        floor = self.guard.floor(now, self.slit_module(), self.max_position)
        allowed = allowed_ends(self.max_position, closed_allowed=floor is None)
        if decision.reason == Reason.SCHEDULE and self.rules.schedule.phase(now) is Phase.NIGHT:
            end = 0 if 0 in allowed else None
        elif self.ends.due(self.settings.reference_moves):
            end = choose_end(self.position(), 0 if kind == "module" else value, allowed)
        else:
            return None
        return None if end is None or self.adapter.module_position() == end else end

    async def _start_reference_run(self, target: Target, decision: Decision, now: float) -> bool:
        """Go to an end first; the move to the target follows on arrival. True when started."""
        end = self._reference_end(target, decision, now)
        if end is None:
            return False
        self.detour, self.detour_end = target, end
        await self._move(end, automatic=True)
        return True

    async def async_continue(self) -> None:
        """The cover reported: the follow-up of a move, if one is waiting."""
        if self.detour is not None:
            await self._continue_detour()
        else:
            self._start_slat_step()

    async def _continue_detour(self) -> None:
        """The cover reported: at the end of a reference run, move on to the target; a stuck cover goes
        straight to the target (the arrival check has reported it)."""
        target = self.detour
        assert target is not None
        if self.adapter.module_position() == self.detour_end or self.stuck:
            self.detour = None
            await self._send(target)

    # --- slat step of a venetian blind (#131) --------------------------------------------------------
    def _opening(self, reason: str, now: float) -> float | None:
        """The slat opening the situation wants; None: no slat step."""
        if self.settings.slats.mode is None or self.storm:
            return None
        moment = datetime.fromtimestamp(now, UTC)
        waiting = self.schedule.morning_waiting(moment)
        what = situation(reason, self.rules.schedule.phase(now), waiting)
        return None if what is None else self.settings.slats.opening(what)

    async def _plan_slat_step(self, target: Target, reason: str, now: float, sent: bool) -> None:
        """Order the step of the situation; `sent`: a move has just started, the step follows on arrival."""
        opening = self._opening(reason, now) if target[0] == "real" else None
        if opening is None:
            self.slats.cancel()
            return
        # a short move cannot close the slats a little: send the position again, which closes them
        closing = (
            self.settings.slats.mode is SlatMode.SHORT
            and not sent
            and self.detour is None
            and not self.arrival.active
            and self.slats.status is SlatStatus.DONE
            and self.slats.holds(target, self.adapter.module_position())
            and (self.slats.has or 0) > opening
        )
        if closing:
            await self._send(target)
            sent = True
        self.slats.order(target, opening)
        if not sent:
            self._start_slat_step()

    def _start_slat_step(self) -> None:
        """Set the slats once the blind stands at the target; in a task, as a short move takes seconds."""
        module, target = self.adapter.module_position(), self.slats.target
        if (
            self.slats.status is not SlatStatus.PENDING
            or target is None
            or self.detour is not None
            or module is None
            or self._motor_running()
            or self.moving() is not None
            or (self._slat_task is not None and not self._slat_task.done())
        ):
            return
        if self.arrival.active:
            if self.arrival.target is None or abs(module - self.arrival.target) > 2:
                return
        elif not self._there(target):
            return
        settings, now = self.settings.slats, time.time()
        amount = self.slats.wanted
        if settings.mode is SlatMode.SHORT:
            amount -= self.slats.has or 0  # only the difference with what the slats have
        seconds = amount if settings.mode is SlatMode.SHORT else 0.0
        if settings.mode is SlatMode.SHORT and (amount <= 0 or module >= 100):
            self.slats.done(module, now)  # nothing to move
            return
        self.arrival.cancel()  # arrived: the step must not look like a command that missed its target
        self.detector.expect_slat(now, seconds + SETTLE)
        self.slats.done(module, now + seconds + SETTLE + SLAT_REPORT)
        self._slat_superseded = asyncio.Event()
        self._slat_task = self.hass.async_create_task(self._async_slat_step(amount, self._slat_superseded))

    async def _async_slat_step(self, amount: float, superseded: asyncio.Event) -> None:
        settings = self.settings.slats
        try:
            if settings.mode is SlatMode.TILT:
                await self.adapter.async_set_tilt(int(amount))
                return
            await self.adapter.async_open_for(amount, superseded)
        except HomeAssistantError as err:
            _LOGGER.warning("Could not set the slats of %s: %s", self.title, err)
            return
        try:  # not every module reports by itself: ask where the blind ended up
            async with asyncio.timeout(SETTLE):
                await superseded.wait()
        except TimeoutError:
            await self.adapter.async_refresh()
            self.observe()

    # --- contacts (#49) -------------------------------------------------------------------------------
    def _read_contacts(self, now: float) -> bool:
        """Read both contacts; true when the door or window has just opened."""
        opened, tilted = self.contacts
        return self.guard.update(self._contact(opened), self._contact(tilted), now)

    def _contact(self, entity_id: str | None) -> bool | None:
        if not entity_id:
            return False
        state = self.hass.states.get(entity_id)
        if state is None or state.state not in ("on", "off"):
            return None  # unavailable: keep the last state
        return state.state == "on"

    def _current(self) -> Target | None:
        position = self.position()
        if position is None:
            return None
        slit = ("module", self.slit_module())
        return slit if position == 0 and self._there(slit) else ("real", position)

    def _with_floor(
        self, decision: Decision, target: Target | None, storm: bool, now: float
    ) -> tuple[Decision, Target | None]:
        """Keep the shutter at least at the lockout or ventilation position; frost and a manual pause
        leave it where it is."""
        floor = self.guard.floor(now, self.slit_module(), self.max_position)
        leave = decision.final and decision.position is None and decision.reason != Reason.LOCKED
        raised = target if leave else raise_to(target, self._current(), floor, storm)
        applied = floor is not None and raised != target
        self.floor_entry = _floor_entry(floor, applied, self.guard) if any(self.contacts) else None
        if not applied or floor is None or raised is None:
            return decision, target
        kind, value = raised
        module = value if kind == "module" else None
        return Decision(0 if module is not None else value, floor.reason, module=module), raised

    async def async_manual(self, position: int) -> None:
        """A user moves the shutter through our entities: no limits, calibrated; counts as manual.

        In a storm only the ends exist: a position in between goes to the nearest end, and a venetian blind
        goes up (#131)."""
        position = max(0, min(100, int(position)))
        if self.storm and self.settings.blind:
            position = 100
        elif self.storm and 0 < position < 100:
            position = 100 if position >= 50 and self.max_position >= 100 else 0
        await self._move(position, automatic=False)

    async def async_stop(self) -> None:
        self._manual(time.time(), "entity")
        # stopped on purpose: the command sent before is not a goal any more (#140)
        self.arrival.cancel()
        self.memory.forget_sent()
        await self.adapter.async_stop()

    def calibration_points(self) -> dict:
        return self.settings.calibration_points

    def next_action(self) -> dict[str, Any]:
        """The next schedule change as the next action sensor shows it; empty without one."""
        change = self.next_change()
        if change is None:
            return {}
        return {
            "at": change.at.isoformat(),
            "phase": change.phase.value,
            "position": self.target_of(change.phase),
            "following": [
                {"at": t.at.isoformat(), "phase": t.phase.value, "position": self.target_of(t.phase)}
                for t in self.next_changes(3)[1:]
            ],
            "overrides": self.overrides(),
            **self.light_gate(),
        }

    def diagnostics(self) -> dict[str, Any]:
        """The shutter's runtime state for the diagnostics file: what its entities show."""
        return {
            "title": self.title,
            "subentry_id": self.id,
            "cover": self.config.cover,
            "data": dict(self.subentry_data),
            "state": {
                "position": self.position(),
                "module_position": self.adapter.module_position(),
                "phase": self.phase().value,
                "reason": str(self.decision.reason),
                "target_position": self.decision.position,
                "manual_pause": self.pause.on,
                "lock": self.lock.to_dict(),
                "stuck": self.stuck,
                "calibrated": self.calibration.calibrated,
            },
            "decision": self.trace(),
            "next_action": self.next_action(),
            "position_memory": self.memory.to_dict(),
        }

    def pause_info(self) -> dict[str, Any]:
        p = self.pause
        return {
            "since": _iso(p.since),
            "until": "next phase" if p.until_next_phase else _iso(p.until),
            "source": p.source or None,
        }


def _floor_entry(floor: Floor | None, applied: bool, guard: OpeningGuard) -> dict:
    """The contacts' line in the decision trace (#56); a position None is the slit."""
    if floor is None:
        return {"rule": "contacts", "priority": 0, "result": "none", "why": "contacts_closed"}
    kind, value = floor.target
    position = None if kind == "module" else value
    why = "opened" if floor.reason == Reason.LOCKOUT else "tilted"
    if not (guard.opened.on if why == "opened" else guard.tilted.on):
        why += "_hold"
    return {
        "rule": "contacts",
        "priority": 0,
        "result": "floor",
        "position": position,
        "applied": applied,
        "why": why,
    }


def _iso(epoch: float | None) -> str | None:
    return None if epoch is None else datetime.fromtimestamp(epoch, UTC).isoformat()
