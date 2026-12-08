---
status: completed
created: 2026-12-08
---
# Session log: NA1, why the stalls: churn, not the cap (2026-12-08)

Continues [training and the Give calculated](./2026-12-07-na1-training-gifts.md) (#133, 88.0%). The numbers are in **`na1-decompiler/docs/synthesis-frontier.md` #134**; this log is the map.

**Links:** [previous session](./2026-12-07-na1-training-gifts.md), [Derive or Measure](../research/philosophy/epistemology/derive-or-measure.md), [changelog](./CHANGELOG.md)

## What happened
- **Chris's guess: the cap.** *Maybe the predictor sees the goal is past the cap, so it never hires; those need several attacks to bring the goal under it.*
  - Every attack predictor does drop a target whose line is over the source's header.
  - A census of every border pair at each season's end (`na1sim.stall`, read-only; all replays reproduce their race rows) says it rarely binds: **93% of stalled seasons in the old-age losses had a target in reach**, 1% a true wall.
- **Why we can't hire.** Chris: *a solo fief might have to hire over several years; depots can refill gold several times a year; it is a matter of coordinating the hires and sends.*
  - The front fief short of its line buys once a year, and no gold is Sent to it in 77% of those years.
  - The stalled empire is 3 fiefs, all front: there are no depots to coordinate.
  - The predictor is not the block either: an attack line stands in 73.5% of stalled seasons, and men do reach it.
- **Where the men go: churn.** In the stalls we take 0.53 fiefs a year and lose 0.37.
  - 65% of the fiefs lost fall within a season of our conquest, three in four to the clan we took them from.
  - 54% of stall conquests left the prize COMING (the AI aiming at it), and 79% of those fell within a season.
- **The stale price.** The planner priced a COMING prize as kept a year 76% / 57% of the time (2-4 / 5-8 fiefs), from round 2's games on an older player. Re-measured on 240 games of the current one (4,282 conquests): **31% / 37%**.
  - The new table (`RISK_ROUND3`): **+6 of 1,920 and +7 of 960 on the holdout**; old-age losses 43 → 37 and 22 → 14.
  - Promoted. **The preset is now 88.3%** (1,695 of 1,920; holdout 88.2%).
- **The hole: null.** Chris: *if a frontline fief overextends, it might create a hole and collapse.*
  - The source fief is lost within a year after a win 9-17% of the time when the prize is left COMING.
  - Pricing that: +5 of 1,920, −4 of 960, so null.
  - As built it also counted the background: a border fief that launched nothing is lost within a year 2-3% of the time anyway. It stays off; the netted price is the version to try.

## Takeaways
- **A measured price belongs to the player that generated it.** The hold table was measured on an older player, and the current one keeps a COMING prize about half as often. Why it changed is not traced. If the cause is the player's later changes to which fights it picks, this is the Lucas critique in miniature. Either way, re-measure the hazard tables with each player generation.
- **Measure the hypothesis, then follow the census.** Both hypotheses (the cap, then hire logistics) were measured, and neither was the block. The same census showed where the men went: they are hired and spent on prizes that are lost. Chris: *if you are going to attack, play for keeps unless you cannot.*
- **Net out the background before pricing a hazard.** A rate measured after an action includes what would have happened without it.

## Commits
na1-decompiler `main`, pushed: `c21be9a`.
- `stall.py` is new: the stall census and its report.
- `RISK_ROUND3` is on (`risk=3` in the preset).
- `RISK_HOLE` is off.

New race bases (gitignored): `traces/refill/base134.jsonl` and `base134ho.jsonl`.

## Open
- **The multi-year hire and the timed Sends** (Chris's logistics, the next step). With honest odds the planner should want the bigger line that holds, which may take an extra hire year.
  - A Send before the striker's turn buys a second hire that year.
  - A Summer Send after the striker has moved waits for the Fall clamp.
- The netted hole price: COMING's excess over the background only.
- Plague stays open, at lower priority (Chris).
