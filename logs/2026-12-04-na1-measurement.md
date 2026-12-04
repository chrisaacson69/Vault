---
status: completed
created: 2026-12-04
---
# Session log: NA1, the reserves, the bribe, and measuring one decision (2026-12-03/04)

Continues [empty-and-refill, the scoped gate and Assign ahead](./2026-12-03-na1-refill.md) (#131, 83.9%). The numbers are in **`na1-decompiler/docs/synthesis-frontier.md` #132**; this log is the map.

**Links:** [previous session](./2026-12-03-na1-refill.md), [changelog](./CHANGELOG.md)

## What happened
- **The reserves.** Stepping through Suruga 7013, Chris noticed the player always kept 1 gold and held back 2 rice at the Summer give. The ROM needs neither: a defender at 0 gold is clamped, and only 0 rice is the instant loss. Racing it is null (both together −17 of 1,920, z −1.36). It is adopted anyway, on the principle that a change correct by the ROM passes if not shown worse. **The preset is now 83.0%** (1,593 of 1,920).
- **Suruga 7013's early attack, replayed.**
  - In Winter, every formation wins Shinano with 165 men.
  - In Fall, the defender holds 426 gold from the harvest, and the AI bribe takes a heavy or solo army: those win 0 of 200 at any size.
  - The bribe targets our strongest unit, so concentrating men makes it worse. At skill 2, morale has to pass 200 to block it.
- **New rules, all null or negative:** a bribe-aware what-if (`BRIBE_AWARE`), Assign in Summer, and a strike hire that counts on the harvest. The bribe-aware rule unified Suruga 7013 but lost 15 games across the benchmark.
- **Chris's measurement questions:** *if we are feeding the same seeds, is it really random? … if we get a win and create no more losses, this is always positive?* And later: *why some positive EV changes don't give positive EV.*
  - Each game is deterministic, but one changed decision re-rolls the rest of it: spending one more gold changed 1,808 of 1,920 games.
  - Stockfish's Fishtest has the same problem. It answers with volume and a sequential test, accepting lost games, and gives simplifications looser bounds.
- **Two new tools:**
  - `na1sim.diverge` finds where a flipped pair first parts and what each side did there. The flips look like luck: in every set, whichever side won attacked more.
  - `na1sim.rulefork` plays one decision of a rule both ways over 10 dice streams, with the dice reseeded per season or per turn. Quieting the dice cut discordance only from 13% to 9%; the rest is the game's own chaos.
- **What the fork found:** the bribe-aware rule costs about 1.5% per decision, and two of three readings show how: it trains or hires where base would strike, so the next attack slips most of a season.

## Takeaways
- **A rule can be right about one battle and wrong about tempo.** Chris: *we are fighting time, and we need to know what costs us tempo.*
- **A race decides adoption, and a fork explains it.** Studying one game doesn't work, and flipped games are mostly draws.
- **A benchmark reused to pick winners breeds a winner's curse:** 8 of the last 10 arms came out slightly negative. A holdout seed set is the check.

## Commits
na1-decompiler `main`, pushed: `e0e2510` (#132: the reserves on by default; `BRIBE_AWARE`, `SUMMER_ASSIGN` and `STRIKE_HARVEST` off; `diverge.py`, `rulefork.py`). New race base: `traces/refill/base132.jsonl` (gitignored).

## Open
- What costs tempo, as macro patterns (Chris is thinking on it).
- The fork as the test for a fix, e.g. the bribe check that never delays a ready strike.
- A holdout seed set to check the winner's curse.
- Per-target formation by survivors (heavy for Shinano, Yamato, Yamashiro, Mino, Suruga, Kaga).
