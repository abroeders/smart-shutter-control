# Stale motor power reading

- Issue: #134
- Status: **built** (2026-12-29; approved the same day)
- Date: 2026-12-29

## 1. Purpose

A motor power reading above the running threshold (5 W) means "the motor runs". When the report that the
power dropped back to 0 W is lost, the sensor keeps its last value and the shutter stays "moving": the cover
entity shows `opening` or `closing` while the shutter stands still, the card draws a closed shutter like the
slit position, a waiting slat step never starts and a motor started by hand is no longer noticed.

## 2. Rule

A reading above the threshold counts as a running motor, **unless** both are true:

1. the power sensor has not reported for longer than the *run limit*, and
2. the physical cover is not `opening` or `closing`.

| | |
|---|---|
| Run limit | travel time × 1.5 + 30 s; 180 s when the travel time is unknown |
| Age of a reading | `last_reported` of the sensor state, so a repeat of the same value keeps it fresh |

The run limit is the deadline the arrival check already uses (`deadline_for`), so there is one definition of
"a move cannot take longer than this". It is measured from the last report, not from the start of the move: a
sensor that reports only once at the start is seen as moving for the whole run.

A stale reading means **not running**, not "no power sensor". The integration keeps treating the shutter as one
with a power sensor (calibration, arrival check, manual operation). No new setting, no new entity.

## 3. Changes

- `core/`: a pure function `motor_running(power, age, limit, cover_moving) -> bool | None` (`None` without a
  reading) with the threshold, next to `deadline_for`.
- `CoverAdapter.motor_running(limit)`: reads value, age and cover state, and calls it. The limit is
  `ArrivalCheck.deadline`.
- `ShutterController` (`async_expire_motor` on the tick) and the calibration assistant use this instead of comparing the power themselves. So a
  calibration step does not wait on a stuck reading until its maximum wait.
- **Re-evaluation without a new event:** the minute tick notices that the detector still has the motor on
  while the reading has become stale, and then does what a cover report does: `observe`, `async_continue` and
  the arrival check. No extra timer: the state is corrected at most one minute after the run limit. The cover
  entity and the card follow with the same tick.

### Manual operation

The run limit is longer than the time a command stays active in `ManualDetector` (travel time + 30 s, or
150 s), so a reading that expires is never taken for someone stopping the shutter halfway. After the expiry
the detector has the motor off again and notices the next start by hand.

## 4. Limits

- A power sensor that reports only at the start **and** a run longer than the run limit would be seen as
  stopped too early. With a known travel time this cannot happen; without one the run has to exceed 3 minutes.
- A stuck reading followed by a move that reports exactly the same value again gives no state change; that
  start is seen at the next report of the cover.
- The integration does not ask the device to refresh the power value.

## 5. Tests

- core: below and above the threshold; fresh and stale; stale while the cover is `opening`; no reading; limit
  with and without travel time.
- controller: stuck reading → `open`/`closed` after the tick, no manual pause, a later manual start is
  detected; a single report at the start stays "moving" for a full run.
- assistant: a calibration step ends with a stuck reading.

## 6. Documentation

- `docs/faq.md` (troubleshooting): "The shutter stays *opening* or *closing*", with an example of the limit
  (travel time 40 s: 90 s after the last report, plus at most a minute). In all languages of the docs.
- `docs/architecture.md`: the rule in the manual operation text, the adapter method in the class diagram and
  the tick in the sequence diagram.
- No screenshots: no form, entity or card changes.
