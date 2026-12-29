# Minimum position, heat slit and reference run

- Issue: #127
- Status: **draft**
- Date: 2026-12-29

## 1. Purpose

Two wishes for shutters that must not close completely:

1. **Minimum position** (from #127): a shutter whose automatic control never goes below, for example, 25 %, so
   a gap stays open.
2. **Slit instead of closed in the heat:** *Close above* (high outdoor temperature) and a heat protection
   position of 0 % may send the shutter to the slit (bottom bar on the sill, slats apart) instead of fully
   closed.

Both stop the shutter from visiting a limit switch. Section 3.3 explains why that is a problem for the
calibration and how it is handled; that part decides whether the feature is safe to ship.

## 2. What the user sees

Per shutter, under *Reconfigure → Settings*:

| Setting | Default | Meaning |
|---|---|---|
| Minimum position | 0 % | automatic control never closes the shutter further; by hand it can. At most the maximum position |
| Heat: closed means | Closed | *Closed* or *Slit*: where *Close above* and a *Heat protection position* of 0 % send the shutter |
| Reference run after | 7 days | when the shutter has not been at an end for this many days, a scheduled move first goes to that end; 0 = never |

- *Minimum position* is also a number entity next to *Maximum position*, with the same *Settings and entities*
  behaviour. The card shows it as a mark at the bottom of the window, like the orange mark of the maximum.
- The shutter's sensor shows when each end was last reached and whether a reference run is due. The card's
  reason list shows *Reference run* while one is going on.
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
| storm | the minimum does not apply: only fully open or fully closed is safe |
| frost | unchanged: nothing moves |
| the calibration assistant | not limited |

- The effective minimum is `min(minimum, maximum)`. The form refuses a minimum above the maximum. Lowering the
  maximum below the minimum from the entity keeps both valid through that rule.
- Module targets (the slit, a floor) do not pass `PositionLimiter` today; they get the same check: a slit is
  real 0 %, so with a minimum above 0 it becomes the real position `minimum`.
- Home Assistant shows the cover as *closed* only at 0 %: a shutter with a minimum never is. The FAQ says so
  (automations that wait for *closed*).

### 3.2 Slit in the heat

- *Heat: closed means = Slit*: the temperature limit (`HEAT_LIMIT`) and heat protection with a target of 0 %
  send the module to the slit position (`slit_module()`), as the schedule's slit phase does. A heat protection
  position above 0 % is not changed.
- The cold limit, winter mode, night and glare keep their targets: the choice is about heat.
- The decision keeps its reason (`heat_limit`, `sun`); the trace shows the slit as target.
- With a minimum above 0 the slit becomes the minimum (3.1).

### 3.3 Why the calibration can drift, and the reference run

**What is known.** The integration sends intermediate positions as `set_cover_position`. The module runs them
on its own travel-time estimate, and that estimate is only corrected when it reaches a limit switch
(`adapter.py`: the ends go by the module's open/close; `docs/calibration.md`). The calibration maps real
positions to module positions, so every error in the module's estimate moves the shutter by the same amount.
Without a visit to an end the errors add up and nothing in the integration notices.

**What is not known.** How fast it drifts depends on the module (travel-time rounding, motor load, a sticking
shutter). It has not been measured here, so the design does not promise a number of days.

**What changes.** Today the night phase closes every shutter to 0 %, which is the closed end, and the day phase
opens to *Open position* (100 % by default). The new settings can remove those visits:

| Minimum | Maximum / open position | Ends visited by automatic control | Needs a reference run |
|---|---|---|---|
| 0 | 100 | both, daily | no |
| above 0 | 100 | open | closed end |
| 0 | below 100 | closed | open end |
| above 0 | below 100 | none | both ends |

A *Maximum position* of 80 % (a plant on the sill) together with a minimum of 25 % is a realistic combination
and falls in the last row.

**Alternatives.**

- *Forbid the last row:* too restrictive, it is exactly the case of a plant on the sill and a gap.
- *A reference run at a fixed time:* a shutter that moves to an end and back at night or in the morning
  disturbs for no reason.
- *Only document it:* leaves the calibration to drift without a sign.
- *Detour on scheduled moves (chosen):* the shutter is already moving towards that end, so the extra travel is
  the distance from its target to the end and back.

**Reference run.**

1. The controller remembers per shutter when each end was last reached: the cover reported 0 % (closed end)
   or 100 % (open end) after an open or close command, whoever sent it (our automation, the module's own
   switch, a storm, `force_open`, the calibration assistant). At first start both ends count as reached.
2. An end is *due* when it was not reached for *Reference run after* days.
3. When an end is due and a **scheduled** automatic move (phase change, sleep-in end, winter) goes towards
   it, the controller first sends the open or close command, waits until the cover has arrived (the existing
   arrival check and motor-power logic), records the end and then moves to the target. If the end stays due
   for twice the interval, any automatic move towards it will do, except the ones listed next.
4. **Never** as a detour: during frost, with a manual pause or a lock `hold`, with the automatic switch off,
   during calibration, and, for the closed end, while a door or tilted-window contact holds a floor
   (lockout: closing fully would lock a person out). A storm goes to an end anyway.
5. If someone interrupts the detour, the end is not recorded and the next scheduled move tries again. A cover
   that does not arrive is reported as stuck by the arrival check, as today.

Examples:

| Settings | Evening phase | Morning phase |
|---|---|---|
| minimum 25 %, interval 7 days, day 7 | night: 100 → 0 → 25 % (once, closed end due) | none: the open end is visited daily |
| maximum 80 %, minimum 25 %, interval 7 days | the closed end is due on day 7: 80 → 0 → 25 % | the open end is due on day 7: 25 → 100 → 80 % |
| minimum 0 %, maximum 100 % | nothing: night closes fully every day | nothing |

A cover without open and close support gets the same detour with `set_cover_position` 0 or 100; that cannot
prove the limit switch was reached. The documentation says so.

## 4. Structure

- `core/ends.py` (pure): `EndTracker` (`reached(position, now)`, `due(now, interval_days)` → closed, open or
  none) and the reference-run state machine.
- `PositionLimiter.limit(target, maximum, storm, minimum=0)`.
- `ShutterController`: owns the tracker (stored with the runtime state), applies the minimum to module
  targets, performs the detour before an automatic move.
- `TemperatureLimitRule` and the heat rule get the choice and `slit_module`, like the daily rule.
- Settings: `CONF_MIN_POSITION` (number entity too), `CONF_HEAT_CLOSED` (select `closed`/`slit`),
  `CONF_REFERENCE_DAYS`; translations in all eleven languages, `docs_links` unchanged (same page).

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Due: an end not reached for N days
    Due --> Running: scheduled move towards that end, no safety exception
    Running --> Idle: cover reports the end, then moves to the target
    Running --> Due: interrupted or stuck, end not recorded
    Due --> Idle: the end is reached some other way
```

```mermaid
sequenceDiagram
    participant S as Schedule (night)
    participant C as ShutterController
    participant E as EndTracker
    participant A as CoverAdapter
    S->>C: target 0 %, minimum 25 % → 25 %
    C->>E: due(now, 7 days)?
    E-->>C: closed end
    C->>A: close_cover
    A-->>C: reports 0 %
    C->>E: reached(0, now)
    C->>A: set_cover_position(module of 25 %)
```

## 5. Tests

- Limiter: minimum with maximum, storm, the effective minimum; a module target (slit) under a minimum.
- Heat slit: `HEAT_LIMIT` and heat protection with 0 %, with and without the choice; positions above 0 unchanged.
- `EndTracker`: both ends, interval, first start, an end reached by hand, 0 days = never.
- Reference run: detour before a scheduled move, not during frost, pause, lock, contacts floor (lockout),
  interrupted detour, twice the interval fallback, a storm.
- Controller with a fake cover: the sequence from section 4, and no detour with minimum 0 and maximum 100.
- Translations: every new key in all eleven languages (existing test).

## 6. Documentation

`docs/configuration.md` (three settings, a worked example per row of the table in 3.3), `docs/entities.md`,
`docs/calibration.md` (a section *Shutters that never reach an end*), `docs/how-it-works.md` (which rule wins:
minimum, slit), `docs/faq.md` (*closed* never reached), `docs/architecture.md` (diagrams, patterns), the Dutch
pages, the changelog, screenshots (shutter settings form, the card with the minimum mark; demo data), and
this design in line with what is built.

## 7. Out of scope

- A different minimum per phase (for instance a gap only at night); one minimum for all automatic control.
- Measuring the drift or correcting it from the motor power; an automatic recalibration.
- Slit for the cold limit, winter mode or glare.

## 8. Decisions for approval

1. Interval 7 days, 0 = off, per shutter. (Recommended: it only triggers when an end was really not visited.)
2. `force_closed` ignores the minimum. (Recommended: like `force_open` and the maximum.)
3. The slit choice applies to both heat rules, per shutter. (Alternative: only *Close above*.)
4. The card gets a minimum mark. (Alternative: leave the card for later.)
5. Heat slit in the same issue as the minimum, or a new issue?
