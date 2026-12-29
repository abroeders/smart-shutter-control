# Venetian blinds: slat step after sun protection and storm

- Issue: #131
- Status: **approved** (2026-12-29)
- Date: 2026-12-29

## 1. Purpose

A venetian blind is not a roller shutter: besides its height it has slats that can be opened or closed. Two
things go wrong today (suggested in #127):

1. **Slats after sun protection.** Heat or glare protection lowers the blind, and the slats stay closed. A short
   move up (about 2–3 seconds) opens them again (*tilt*), so light comes in without the sun's heat. The
   controller must not take that small move for manual operation, must not conclude that the blind is open
   again, and must not send the blind down again to undo it.
2. **Storm.** A blind must go fully up at once. *Storm position* *nearest* or *closed* can close it, and a
   *Maximum position* below 100 % closes it today (`storm_target`): fine for a roller shutter, wrong for a blind.

Answers from the interview (2026-12-29): both ways of controlling the slats are supported (a cover with a tilt
position, and the short move), the slats open after every sun protection move down, and in a storm a blind always
goes fully up.

## 2. What the user sees

Per shutter, under *Reconfigure → Settings*:

| Setting | Default | Meaning |
|---|---|---|
| Type | Roller shutter | *Roller shutter* or *Venetian blind*. The three settings below appear for a blind |
| Slats after sun protection | on | after heat or glare protection has lowered the blind, open the slats |
| Slat control | found from the cover | *Tilt position* (the cover supports `set_cover_tilt_position`) or *Short move up*; the form offers only what the cover can do, a cover with a tilt position defaults to it |
| Slat opening | 50 % | only with *Tilt position*: the tilt position that opens the slats |
| Short move | 2.5 s | only with *Short move up*: how long the blind moves up, 1–10 s |

**The type is chosen per shutter (slave device), when adding it and when reconfiguring it** (request by Arno,
2026-12-29). *Type* is a field on the first page of the add flow, next to the cover; the second page (step `details`)
then shows the settings that fit. Reconfiguring shows the same, so a roller shutter can be changed into a blind and back
(settings of the other type are kept, not deleted). What follows the type:

| Setting | Roller shutter | Venetian blind |
|---|---|---|
| Slats after sun protection, Slat control, Slat opening, Short move | hidden | shown |
| *Storm position* (schedule page, override) | shown | hidden: always fully up |
| Slit: *Slit phase*, *Slit (module position)*, *Night slit*, *Heat: closed means* | shown | hidden and not used: a blind has no slit (the schedule goes from night straight to day) |
| *Maximum position*, *Minimum position*, *Night position*, *Reference run after* | shown | shown |
| Calibration (lift point, window height) | shown | shown, see point 5 of section 8 |
| Window, sun, heat, glare, contacts, lockout and ventilation settings | shown | shown |

- A blind ignores *Storm position*: in a storm it goes fully up (100 %), also above a *Maximum position*, and the
  slats are left alone. The form hides *Storm position* on the shutter's schedule page for a blind.
- The sensor *Reason* gets the attribute `slat_step` (`pending`, `done` or `none`); the cover entity shows the
  slats' tilt position when the cover reports one.
- Defaults change nothing for existing installations: every shutter is a roller shutter.

## 3. Behaviour

### 3.1 The slat step

The step follows a move down that **a sun protection rule ordered** (`Reason.SUN` or `Reason.GLARE`) and that has
**arrived** (the arrival check's `ARRIVED`, or the report of the module position within tolerance of the
target). It is a follow-up action, the same mechanism as the reference run of #127: the controller keeps the
step pending and carries it out when the cover reports the target.

- *Tilt position:* `cover.set_cover_tilt_position` with *Slat opening*. The height does not change, so nothing
  else needs to know about it.
- *Short move up:* `cover.open_cover`, then `cover.stop_cover` after *Short move* seconds. The blind ends a few
  per cent higher than its target.

The step is skipped when the target is not a move down, during a storm, frost, a manual pause or a lock, and when
automatic control is off. It happens **once per move**: a new target that is reached gives a new step; an evaluation
with an unchanged target gives none. When the sun protection ends and the blind goes up, nothing special happens:
the slats follow the move.

### 3.2 The short move is not manual operation

The short move changes the module position without a command of the usual kind. Without help three things go wrong,
and each gets its fix:

| Problem | Fix |
|---|---|
| `ManualDetector` sees a position change nobody sent and starts a manual pause | the controller tells the detector about the step (`expect_slat(now, seconds)`): reports during the move and the settle time that follows are not manual; the position after the stop becomes the new baseline |
| The arrival check judges the move as a command that did not reach its target and retries or reports *stuck* | the step does not go through `CoverAdapter.async_move` (no `on_send`, no arrival check): its own methods `async_open_for(seconds)` and `async_set_tilt(position)` |
| The blind is now a few per cent above the target; the rules, the manual-pause resume check and `_there` see a different position and send the sun protection position again, which closes the slats | `SlatState.rise` records how far the module ended above the target after the step. `_there` accepts a module position in `[target, target + rise]` until the next move starts. Rules still see the real position; caps only act on a target change (`last_target`) |

The step does not count for the reference run (#127): it is neither a position command nor a visit to an end.

The calibration is not changed: the position after the step is read through the model like any other, so the
real position shown is a few per cent higher than the target. The documentation says so.

### 3.3 Storm

- `storm_target(position, mode, max_position, wanted, blind)`: for a blind the target is always 100, whatever the
  mode and the *Maximum position*. `StormRule` gets a `blind` callable like its other settings.
- `PositionLimiter` in a storm: for a blind with a maximum below 100 % the result is 100, not 0. The controller
  passes the type; `async_manual` in a storm sends a blind to 100.
- A blind does not take a slat step after a storm. The storm's end moves it to what the other rules want; a sun
  protection target then gives a normal step.

| Situation | Roller shutter | Venetian blind |
|---|---|---|
| storm, *Storm position* nearest, maximum 100 % | nearest end | 100 % |
| storm, maximum 80 % | 0 % | 100 % |
| storm, *Storm position* closed | 0 % | 100 % (the setting is ignored) |
| frost | not moved | not moved |

## 4. Structure

- `core/slats.py` (pure): `SlatSettings` (mode, `None` when the step is off; opening, seconds), `SlatState` (status,
  target, `base`, `rise`, the expectation window) and `step_wanted(reason, position, target)`.
- `core/manual.py`: `ManualDetector.expect_slat` and the baseline update.
- `core/weather.py`: `storm_target` and `StormRule` with the type; `core/limits.py`: the storm case for a blind.
- `adapter.py`: `async_open_for(seconds)` (open, sleep, stop; cancellable) and `async_set_tilt(position)`;
  `supports_tilt()`.
- `subentry_flow.py`: *Type* on the first page, the second page built from the type (a schema per type, like the
  daylight pages); `shutter_settings.py` / `const.py`: `CONF_SHUTTER_TYPE`, `CONF_SLATS`, `CONF_SLAT_MODE`, `CONF_SLAT_OPENING`,
  `CONF_SLAT_SECONDS`; the subentry form and translations in all eleven languages.
- `controller.py`: pending step, carried out in the same place as the reference run's follow-up
  (`async_continue_detour` becomes `async_continue`); `_there` with the rise.

```mermaid
sequenceDiagram
    participant R as Rules (heat)
    participant C as ShutterController
    participant D as ManualDetector
    participant A as CoverAdapter
    R->>C: cap 30 %, reason sun
    C->>A: set_cover_position(30 %)
    A-->>C: cover reports 30 %
    C->>D: expect_slat(now, 2.5 s)
    C->>A: open_cover
    Note over C,A: 2.5 s
    C->>A: stop_cover
    A-->>C: cover reports 33 %
    C->>C: rise = 3, step done
```

```mermaid
stateDiagram-v2
    [*] --> None
    None --> Pending: a sun protection move down is ordered
    Pending --> Done: the cover reports the target, the step starts
    Pending --> None: manual, off, paused, stuck or no target
    Done --> None: next move starts
```

**The card** (added while building): the cover entity of a blind has the device class `blind` and shows the
tilt position; the card draws a blind with separate slats, open (tilt position, else `slat_step` `done`) or
closed. It shows the slats and does not operate them.

## 5. Tests

- `storm_target` and the limiter for a blind: all modes, a maximum below 100 %, the roller shutter unchanged.
- `ManualDetector`: a slat move inside the window is not manual, outside it is; the baseline after the stop.
- `SlatState`: the rise, `_there` inside `[target, target + rise]` and outside.
- Controller with a fake cover: step after a heat move down (both modes); none after the schedule, a storm, a
  pause, a lock; once per move; no new sun protection command after the step; no *stuck* issue; the reference run
  counter unchanged.
- Form: the slat settings appear for a blind only, the mode offers only what the cover supports.
- Translations: every new key in all eleven languages (existing test).

## 6. Documentation

`docs/configuration.md` (the settings with a worked example), `docs/how-it-works.md` (the slat step, the storm
table), `docs/entities.md`, `docs/faq.md` (*the blind goes up a little after sun protection*),
`docs/architecture.md` (diagrams, patterns), the translated pages (Dutch now, German, French and Spanish after),
the changelog, the README (experimental), screenshots of the shutter forms and of the card with a blind, and this design in line with what is
built.

## 7. Out of scope

- Slat angle that follows the sun's elevation (cut-off tracking).
- Slat steps after the schedule's moves (dusk, night position) or after manual operation.
- Measuring the right *Short move* with the motor power sensor; the user sets it.
- Roller shutters (#127).

## 8. Open points for approval

1. **Short move default 2.5 s** and **Slat opening default 50 %**: guesses until tried on a real blind.
2. **Decided (Arno, 2026-12-29): the type is a setting of each shutter**, on the add page and when reconfiguring, not of the base controller (a house can have both). The other settings follow it (section 2).
3. **The step is skipped for a target of 0 %?** Proposed: no, a fully lowered blind still gets its slats opened.
4. **Cover with a tilt position and no `stop`:** the tilt mode is used; the short move needs `open_cover` and
   `stop_cover`, and the form says so when the cover lacks them.
5. **Calibration for a blind:** the assistant measures a roller's lift point and gap zone. Proposed: keep it
   available (the travel time and the position curve are useful for a blind too) but leave out the slit and
   lift-point steps. To be checked against `calibration_flow.py` when building.
6. **Hidden schedule fields for a blind:** the slit fields stay in the stored overrides so switching back
   restores them; the schedule treats a blind as without slit phase and *Night slit* off.
