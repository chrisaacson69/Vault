# CivRev — tools (engines/generators)

The exploratory models for the CivRev strategy space — the analog of NA1's sim/tools, scaled to a
tables+measurement game (no decompiled engine to emulate). Each tool consumes the structured [`data/`](../data/README.md) and tests a claim in the
[thesis](../../../../research/gaming/civ-revolution-wide-rush.md).

## Engines
1. **`tech-frontier.py` — the dominance frontier over the tech tree.** Plot beaker-cost vs first-discover-
   bonus value; surface the *thin spine* (the few techs that dominate) and the dominated bulk. Pure function
   of the captured tech table — **buildable now**, no measurement needed. Tests: "the research path is much
   thinner than it looks."
2. **`wide-vs-tall.py` — the MIRR model.** Compare "mint a city via Republic 1-pop settler" vs "grow a city
   organically". **Built 2026-12-31**, results [below](#wide-vs-tall--first-results).
3. **`opening-rush.py` — decapitation-rush feasibility.** Given AI opening tempo (~5/~10) + map layout +
   hut/gold RNG, how many capitals fall before turn ~10? **Blocked on measurement** (AI tempo, contact-
   immunity, lone-Warrior-vs-capital). Tests the opening exploit's ceiling/variance.

## tech-frontier — v1 status & v2 axes
**v1 (built, runs):** values ONLY each tech's first-discover bonus, in gold-equivalent, as a
function of city count. Confirmed two thesis claims from grounded data: the **thin spine** (4 of 46
techs Pareto-dominate the tree) and the **1→2-city regime flip** (one-time bonuses like Free Walls
lead the single-city opening; per-city bonuses like Irrigation/Literacy take over once you expand).
Magnitudes ride on soft weights; the *structure* (per-city scales with width × time; one-time is
flat) is grounded in the bonus types.

**Known limitation — "pure math without context" (Chris).** First-bonus ROI is ONE projection of a
multi-axis value. v2 axes, from observed play:
1. **Unlock value** — a tech is worth what it *enables*, not just its bonus. Code of Laws → **Republic**
   (the 1-pop-settler engine) dwarfs its Free Trading Post; Pottery's bonus is nothing but it unlocks
   Hanging Gardens. *Needs the governments table (gap) + wonder/unit valuation.*
2. **Capability ≠ hammer cost** — a free Catapult's value is "sieges behind walls," not 20 hammers
   (the face-efficiency trap, see research/gaming/capability-without-leverage.md). *Needs a unit
   tactical-role model (siege / naval / map-control), not just A/D/M.*
3. **Placement/control context** — Free Walls auto-lands on the "best-developed" city, not where
   you need it → value below face. *Hard to model without the placement rule (needs a measurement oracle).*
4. **Inter-tech dominance** — Navigation *looks* great but is dominated by Steam Power (Galleon
   2/2/3 ⪯ Cruiser 6/6/5 for +10 cost, and Steam Power is on the path you walk anyway). **GROUNDED
   and buildable now** from the units table: flag any tech whose unlocked unit is Pareto-dominated by
   a not-much-deeper tech's unit. The dominance-frontier lens applied to *unlocks* — catches the traps
   v1's first-bonus ROI can't see.
   **→ BUILT: `trap-detector.py`.** Criterion = *dead-end leaf tech + dominated unit* (not raw
   domination, which is the tree's default). Flags Navigation/Galleon as the lone tech-trap; refuses
   to flag the on-path progression line; also surfaces negative-window unit-traps (Legion ⪯ the
   *cheaper* Horseman).
   **SCOPE OF THE VERDICT (don't misread "trap" as "never correct").** The flag means *dominated in
   expectation, for a default CIV-AGNOSTIC build, on A/D/M alone*. Three dimensions live outside it:
   - **Civ start** — Spain *begins* with Navigation (+doubled exploration cash, +1 naval combat,
     Conquistador): free Galleons make it her core line, not a trap. The frontier is relative to the
     starting hand; a civ-start modifier would flip the verdict. *(v2 dimension.)*
   - **Option value** — the Galleon's worth is the *option* to race Atlantis first (info-conditional,
     legit hidden-but-trackable) or snipe a city in the pre-Cruiser window, not its 2/2/3 floor.
     Option-value rent the stat-check can't see. *(ties to research/gaming/capability-without-leverage.md.)*
   - **Variance** — it's a low-floor/fat-ceiling *gamble*, not a value pick: dominated in expectation,
     game-sealing in the right hands/map. "Not dominated, not Cannon."
   - A/D/M also ignores special abilities (Submarine stealth, siege-through-walls) → the v2
     **capability** axis (#2), still open.

## wide-vs-tall — first results
For each horizon it finds the plan with the most total trade, with and without Settlers, by exact search.
Tests compare it with a separate brute-force version and catch a planted error. Ratio of best wide to best tall:

| | Rome T40 | Rome T60 | no Republic T40 | no Republic T60 |
|---|---|---|---|---|
| Base | 1.31 | 3.36 | 1.07 | 1.83 |
| Settlers cost 40 | 1.00 | 1.45 | 1.00 | 1.22 |
| Settlers cost 60 | 1.00 | 1.14 | 1.00 | 1.06 |
| Production tiles give 1, not 2 | 1.00 | 1.25 | 1.00 | 1.15 |
| Half of new cities lost | 1.00 | 1.29 | 1.00 | 1.06 |

- **Settling starts to pay at turn 32 for Rome** (which starts with Republic) **and 38 without Republic.**
- **Wide is behind for a long time first.** Rome's best turn-60 plan has 28 trade by turn 40, against 342 for one city.
- **The size of the win is fragile, its direction isn't:** Settler price and production per tile matter most.
- **The growth limit (8, 16 or 31) made no difference** through turn 60.
- **Left out:** land limits, enemies, happiness, research, resources, later buildings, wonders, spending gold, and the
  value of the empire after the horizon.

**Fresh-reader check, 2026-12-31:** a separate agent rebuilt the model and matched every ratio it re-ran. It found that
the first version's main case, Republic from turn 20, can't happen: Republic needs 120 trade of techs and no plan
collects more than 98 by then. In its own variant, where a civilization other than Rome must earn Republic, the turn-60
lead was at most 2.1. It also found no source for "Settler prices rise with each one built"; both were corrected.

## Shared data
`civrev_data.py` is the single source of truth (tech table w/ cost+prereq+bonus, unit stats, prod
costs), grounded to `raw/civrev-*.md`. Both `tech-frontier.py` and `trap-detector.py` import it so the
tables can't drift between tools. `civrev_rules.py` holds the city rules, each with its source. Not built:
`opening-rush.py` (waits on AI tempo). See [evidence](../evidence.md).

## Principle
Deterministic generators over validated data beat hand-analysis (the vault's *mechanical → generator*
rule): where an answer is a function of the captured tables, write the function; reserve judgment calls for
where the data genuinely runs out. Keep every tool's output traceable to a `data/` value + its `raw/`
provenance.
