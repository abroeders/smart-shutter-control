# Minimum position, night position, heat slit and reference run

- Issue: #127
- Status: **built** (2026-12-29; approved the same day)
- Date: 2026-12-29

## 1. Purpose

Three wishes for shutters that must not close completely:

1. **Minimum position** (from #127): a shutter whose automatic control never goes below, for example, 25 %, so
   a gap stays open. The reporter's case: bedroom shutters at night, so a little light comes in for a trip to
   the bathroom without waking anyone, and a cat that sits on the sill. Today they lower the shutter by hand,
   and automatic control closes it again after the manual pause.
2. **Night position** (from the reporter's reply): the night phase does not close fully but goes to the slit
   or to a chosen position, while heat protection by day may still close fully. Today the night is always 0 %.
3. **Slit instead of closed in the heat:** *Close above* (high outdoor temperature) and a heat protection
   position of 0 % may send the shutter to the slit (bottom bar on the sill, slats apart) instead of fully
   closed.

All three stop the shutter from visiting the closed limit switch. Section 3.4 explains why that is a problem for the
calibration and how it is handled; that part decides whether the feature is safe to ship.

## 2. What the user sees

Per shutter, under *Reconfigure → Settings*:

| Setting | Default | Meaning |
|---|---|---|
| Minimum position | 0 % | automatic control never closes the shutter further; by hand it can. At most the maximum position |
| Night position | Closed | in the schedule (base settings, with a per-shutter override like *Open position*): *Closed*, *Slit* or a position in %; the position of the night phase |
| Heat: closed means | Closed | *Closed* or *Slit*: where *Close above* and a *Heat protection position* of 0 % send the shutter |
| Reference run after | 4 moves | after this many moves without reaching an end, the next move first goes to an end; 0 = never |

- *Minimum position* is also a number entity next to *Maximum position*, with the same *Settings and entities*
  behaviour. The card shows it as a mark at the bottom of the window, like the orange mark of the maximum.
- The shutter's sensor shows the number of moves since an end and whether a reference run is due. The card's
  `reference_run` attribute tells when one is going on.
- Defaults change nothing for existing installations.

## 3. Behaviour

### 3.1 Minimum position

The limit is applied last, like the maximum, to every automatic target.

| Situation | With a minimum of 25 % |
|---|---|
| night, winter (closed all day), *Close above/below*, heat and glare protection | not below 25 % |
| the morning slit (a module position with the bar on the sill) | 25 % real opening instead |
| ventilation and lockout floors | unchanged: they are minimum heights themselves |
| manual operation (card, cover entity, the module's own buttons) | may go lower |
| lock `hold` | unchanged; `force_open` unchanged; `force_closed` ignores the minimum, like `force_open` ignores the maximum: an explicit order |
| storm | the minimum does not apply: only fully open or fully closed is safe. |
| frost | unchanged: nothing moves |
| the calibration assistant | not limited |

- The effective minimum is `min(minimum, maximum)`. The form refuses a minimum above the maximum. Lowering the
  maximum below the minimum from the entity keeps both valid through that rule.
- Module targets (the slit, a floor) do not pass `PositionLimiter` today; they get the same check: a slit is
  real 0 %, so with a minimum above 0 it becomes the real position `minimum`.
- Home Assistant shows the cover as *closed* only at 0 %: a shutter with a minimum never is. The FAQ says so
  (automations that wait for *closed*).

### 3.2 Night position

- The schedule gets *Night position* beside *Dusk position* and *Open position*: the setting `night_position`
  (0 to 100 %, default 0) and the switch `night_slit` (default off; on: the night goes to the slit and the
  percentage is ignored). A shutter can override both, as it can the other schedule values.
- `DaySchedule.target(Phase.NIGHT)` returns the position; with `night_slit` the daily rule sends the slit
  module target, as it does in the slit phase.
- Only the night phase changes. Winter mode ("closed all day") and *Close above/below* stay closed, and a
  shutter closed in winter stays closed in the evening as before.
- The *Minimum position* still applies: the night goes to the higher of the two.
- **Closed first:** when the night phase moves the shutter to a target above 0 % (night position, slit or
  minimum), it first goes fully closed with the close command, waits until the cover has arrived, and then
  moves to the target. The module corrects its position estimate at the closed end every night, so the night
  position cannot make the calibration drift. This is the reference run of 3.4, forced for the night phase.
  It adds only the distance from the target to the end and back (100 → 0 → 25 %).
- No detour when it is not allowed (3.4: a door or tilted-window contact holds a floor, frost, manual pause,
  lock `hold`, automatic control off): the shutter then goes straight to the target. No detour when the
  shutter already is at the target.

| Settings | Night | Heat protection by day |
|---|---|---|
| default | closed | as set |
| *Night position* 25 % | closed first, then 25 % | as set, may close fully |
| *Night slit* on | closed first, then the slit | as set |
| *Minimum position* 25 % | closed first, then 25 % | not below 25 % either |

### 3.3 Slit in the heat

- *Heat: closed means = Slit*: the temperature limit (`HEAT_LIMIT`) and heat protection with a target of 0 %
  send the module to the slit position (`slit_module()`), as the schedule's slit phase does. A heat protection
  position above 0 % is not changed.
- The cold limit, winter mode, night and glare keep their targets: the choice is about heat.
- The decision keeps its reason (`heat_limit`, `sun`); the trace shows the slit as target.
- With a minimum above 0 the slit becomes the minimum (3.1).

### 3.4 Why the calibration can drift, and the reference run

**What is known.** The integration sends intermediate positions as `set_cover_position`. The module runs them
on its own travel-time estimate, and that estimate is only corrected when it reaches a limit switch
(`adapter.py`: the ends go by the module's open/close; `docs/calibration.md`). The calibration maps real
positions to module positions, so every error in the module's estimate moves the shutter by the same amount.
Without a visit to an end the errors add up and nothing in the integration notices.

**What is not known.** How fast it drifts depends on the module (travel-time rounding, motor load, a sticking
shutter). It has not been measured here, so the design does not promise a number of days.

**What changes.** Today the night phase closes every shutter to 0 %, which is the closed end, and the day phase
opens to *Open position* (100 % by default). The new settings can remove those visits. One visit to either end
is enough: the module corrects its estimate at whichever limit switch it reaches. So it only matters when
**neither** end is visited, for example *Minimum position* 25 % together with a *Maximum position* of 80 %
(a plant on the sill).

**Alternatives.**

- *Forbid that combination:* too restrictive, it is exactly the case of a plant on the sill and a gap.
- *A reference run at a fixed time or after a number of days:* it disturbs for no reason, and what makes the
  estimate drift is the number of moves, not the time.
- *Only document it:* leaves the calibration to drift without a sign.
- *Count the moves (chosen):* after a number of moves without an end, the next move takes a detour.

**Reference run.**

1. The controller counts, per shutter, the position commands it sends (automatic, and by hand through our
   cover entity) that are not an end command. The count restarts at 0 when the cover reports 0 % or 100 %
   after an open or close command, whoever sent it (our automation, the module's own switch, a storm,
   `force_open`, the calibration assistant). At first start the count is 0.
2. When the count has reached *Reference run after* (default 4), the next automatic move goes **first to an
   end and then to its target**. The controller waits until the cover has arrived (the existing arrival check
   and motor-power logic), records the end (count 0) and moves on.
3. **Which end:** the one with the shortest route current position → end → target. Moving from 25 % to 60 %
   goes via 0 % (85 % of travel) rather than via 100 % (115 %); night from 100 % to a minimum of 25 % goes via
   0 %. An end is left out when it is not allowed:
    - the **open end** when *Maximum position* is below 100 %: that setting may be there because something
      blocks the shutter (a plant on the sill), and the reference run does not push against it;
    - the **closed end** while a door or tilted-window contact holds a floor (lockout: closing fully would
      lock a person out).
   Without an allowed end there is no detour; the count stays and the next move tries again.
4. **Never** as a detour: during frost, with a manual pause or a lock `hold`, with the automatic switch off,
   during calibration. A storm goes to an end anyway.
5. If someone interrupts the detour, the end is not recorded and the next move tries again. A cover that does
   not arrive is reported as stuck by the arrival check, as today.

Examples (*Reference run after* 4):

| Settings | What happens |
|---|---|
| minimum 0 %, maximum 100 % | nothing: night closes fully every day, the count restarts daily |
| minimum 25 %, maximum 100 % | night: closed first, morning: fully open; both ends every day. On a day with many heat protection moves the fifth move first goes via the nearest end |
| minimum 25 %, maximum 80 % | every night 80 → 0 → 25 % (closed first), so the count restarts daily; the open end is never used |
| minimum 25 %, maximum 80 %, door contact open | the closed end is not allowed and the open end is excluded: no detour until the door is closed |

A cover without open and close support gets the same detour with `set_cover_position` 0 or 100; that cannot
prove the limit switch was reached. The documentation says so.

## 4. Structure

- `core/ends.py` (pure): `EndCounter` (`moved()`, `reached_end()`, `due(limit)`) and `choose_end(current, target,
  allowed)` for the shortest route.
- `night_position` and `night_slit` in the schedule values (`DEFAULT_SCHEDULE`, `schedule_options`, the
  overrides), used by `DaySchedule.target` and the daily rule.
- `PositionLimiter.limit(target, maximum, storm, minimum=0)`.
- `ShutterController`: owns the counter (stored with the runtime state), applies the minimum to module
  targets, performs the detour before an automatic move.
- `TemperatureLimitRule` and the heat rule get the choice and `slit_module`, like the daily rule.
- Settings: `CONF_MIN_POSITION` (number entity too), `CONF_HEAT_CLOSED` (select `closed`/`slit`),
  `CONF_REFERENCE_MOVES`; translations in all eleven languages, `docs_links` unchanged (same page).

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Running: the night phase moves the shutter to a target above 0 %
    Idle --> Due: N moves without an end
    Due --> Running: next automatic move, an allowed end exists
    Running --> Idle: cover reports the end, count 0, then moves to the target
    Running --> Due: interrupted or stuck, end not recorded
    Due --> Idle: an end is reached some other way
```

```mermaid
sequenceDiagram
    participant S as Schedule (night)
    participant C as ShutterController
    participant E as EndCounter
    participant A as CoverAdapter
    S->>C: target 0 %, minimum 25 % → 25 %
    C->>E: due(4 moves)?
    E-->>C: yes
    C->>C: choose_end(80 %, 25 %, allowed) → closed
    C->>A: close_cover
    A-->>C: reports 0 %
    C->>E: reached_end()
    C->>A: set_cover_position(module of 25 %)
```

## 5. Tests

- Limiter: minimum with maximum, storm, the effective minimum; a module target (slit) under a minimum.
- Night position: a percentage, the slit, with and without a minimum, a per-shutter override, winter mode
  unchanged.
- Heat slit: `HEAT_LIMIT` and heat protection with 0 %, with and without the choice; positions above 0 unchanged.
- `EndCounter`: counting, restart at an end (also by hand), first start, 0 = never.
- `choose_end`: shortest route, the open end excluded below a maximum of 100 %, the closed end excluded under a
  contact floor, no allowed end.
- Night phase: closed first, then the target; straight to the target under a contact floor, during a pause and
  when already there.
- Reference run: detour on the fifth move, also for heat protection moves, not during frost, pause, lock,
  lockout, interrupted detour, a storm.
- Controller with a fake cover: the sequence from section 4, and no detour with minimum 0 and maximum 100.
- Translations: every new key in all eleven languages (existing test).

## 6. Documentation

`docs/configuration.md` (the settings, *Night position* in the schedule table with a worked example, a worked example per row of the examples in 3.4), `docs/entities.md`,
`docs/calibration.md` (a section *Shutters that never reach an end*), `docs/how-it-works.md` (which rule wins:
minimum, slit), `docs/faq.md` (*closed* never reached), `docs/architecture.md` (diagrams, patterns), the Dutch
pages, the changelog, screenshots (shutter settings form, the card with the minimum mark; demo data), and
this design in line with what is built.

## 7. Out of scope

- A different minimum per phase: the night position covers the night, the minimum covers all control.
- Measuring the drift or correcting it from the motor power; an automatic recalibration.
- Slit for the cold limit, winter mode or glare.
- Venetian blinds (tilt after sun protection, their behaviour in a storm): they work differently from roller
  shutters and need their own design; a separate issue.

## 8. Decisions (all approved 2026-12-29)

1. *Reference run after* 4 moves, 0 = off, per shutter (decided by Arno, 2026-12-29: days were far too long).
2. `force_closed` ignores the minimum. (Recommended: like `force_open` and the maximum.)
3. The night position is a percentage with a *slit* switch, in the schedule with per-shutter override. (Recommended: it follows *Open position* and *Dusk position*.)
4. The slit choice applies to both heat rules, per shutter. (Alternative: only *Close above*.)
5. The card gets a minimum mark. (Alternative: leave the card for later.)
6. The night phase always closes first (no switch). (Recommended: one rule, and the calibration stays safe.)
7. Night position and heat slit are part of #127 (renamed). Venetian blinds are #131.

## 9. As built

- The move counter counts position commands sent through `_move` and `_move_module` (automatic and by hand via
  our cover entity); end commands (0 and 100) are not counted. The count restarts when the cover reports 0 or
  100, whoever sent the command.
- A detour is skipped when the cover already reports the end it should visit; the night's *closed first* is
  skipped the same way (already closed).
- The reference run applies to targets that are not themselves an end, and not to `force_open`, `force_closed`,
  storm or frost decisions.
- The card shows the minimum as an orange mark with a label; the sensor *Reason* has the attributes
  `min_position`, `moves_since_end` and `reference_run`. A *Reference run* entry in the card's reason list was
  left out: `reference_run` is available for it later.
