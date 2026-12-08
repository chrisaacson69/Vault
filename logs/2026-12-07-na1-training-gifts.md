---
status: completed
created: 2026-12-07
---
# Session log: NA1, the macro timeline, training, and the Give calculated (2026-12-04/07)

Continues [the reserves, the bribe, and measuring one decision](./2026-12-04-na1-measurement.md) (#132, 83.0%). The numbers are in **`na1-decompiler/docs/synthesis-frontier.md` #133**; this log is the map.

**Links:** [previous session](./2026-12-04-na1-measurement.md), [Derive or Measure](../research/philosophy/epistemology/derive-or-measure.md), [changelog](./CHANGELOG.md)

## What happened
- **The macro timeline.** Chris asked for RTS-style charts (army, economy against the AIs, battles and events) to find the stalls. `na1sim.timeline` replays a raced game exactly and records every clan each season.
  - Old-age losses stall at about 5 fiefs, beside an AI of like size, without the economic lead.
  - They spend 12.6 years on one fief before the first conquest (9.2 in wins).
  - In 34 of 43 stalls beside a giant there was a season at parity, a median 4.4 years in.
- **Null, all left off:**
  - The second-lowest keep (`AIM_KEEP`): −22 and −17 of 1,920. It buys a richer treasury and a thinner border, but no earlier campaign.
  - The strike horizon: 4, 12 and 16 seasons all scored below 8.
  - Depot growth (`DEPOT_GROW`): −3 and −1. The economy gain comes late.
- **Training was the leak.** Chris: *maybe training turns don't offer any value.*
  - In two stall games we trailed the enemy's skill in all 47 battles, a median 295 against 1,115, so a Train buys about 1% of the enemy's strength.
  - Never training while the peasants have room: **+68 of 1,920 (z +4.71)**, and **+52 of 960 on unseen holdout seeds (z +4.99)**. Old-age losses fell from 124 to 70.
  - Promoted as `TRAIN_SKIP = 2`.
- **Why it earns economy.** Chris: *are we doing double gives?* No:
  - rice given in Winter instead of Summer crosses the Summer mark reset and pays a year sooner;
  - gold given in pieces buys more, because the gain is concave.
- **The Give calculated, not raced.** Chris: *I don't want to race splits; this is a fixed function with 4 variables.*
  - The best split is equal pieces over the Gives left before the Summer reset, and (6 − skill) cancels out of it.
  - The amount that fills the cap has a closed form.
  - One confirming race: **+28 of 1,920 (z +2.30)** and **+9 of 960 on the holdout (z +1.32)**. Old-age losses fell from 70 to 43.
  - Promoted as `GIFT_PLAN = 1`. **The preset is now 88.0%** (1,689 of 1,920; 87.5% on the holdout).

## Takeaways
- **Ask what the fallback action is worth.** The gain came from questioning the Train the player made when it had nothing better to do, not from a new rule.
- **Derive what is a formula; race once to check.** Tuning the split is worth under 1%, below what any race can resolve. The calculation answered it, and one race confirmed the whole rule.
- **The holdout works as a check.** #132's preset scored 81.1% on the fresh seeds against 83.0% on the benchmark, inside the noise (z about 1.2, unpaired). Both new rules held their gains there.

## Commits
na1-decompiler `main`, pushed: `8aa1cfb`.
- `TRAIN_SKIP = 2` and `GIFT_PLAN = 1` are on by default.
- `vmprims.stat_gain` is new.
- `AIM_KEEP`, `DEPOT_GROW` and `TRAIN_LEAD` are off.
- `timeline.py` is new.

New race bases (gitignored): `traces/refill/base133.jsonl` and `base133ho.jsonl`.

## Open
- The parity window: strike the future giant while he is our size (34 of 43 stalls had one), tested with `rulefork`.
- Price a hire by the skill dilution it causes (recruits blend in at 60-79).
- The gold the cap leaves unspent: from year 10, a quarter of the Give budget buys nothing. Hire or send it.
