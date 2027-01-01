---
status: active
created: 2026-12-31
published: true
layout: layouts/page.njk
title: "Civilization Revolution — Evidence and Open Gaps"
permalink: /projects/game-annotation/civ-revolution/evidence/
---
# Civilization Revolution — Evidence and Open Gaps
> What is known about the real game's rules, where each fact comes from, and what still has to be measured. The project was parked on 2026-06-22 for lack of a measurement oracle. On 2026-12-31 that turned out to be wrong: the Xbox 360 version had never been considered.

**Links:** [Project Hub](./README.md) · [Data](./data/README.md) · [Tools](./tools/README.md) · [The thesis](../../../research/gaming/civ-revolution-wide-rush.md)

**Target version: Xbox 360, patch 1.3.** The best evidence covers that version.

## Sources
| Source | What it gives | Limit |
|---|---|---|
| [rerevved](https://github.com/ReRevvedRecomp/rerevved) | A fan-made native Windows port of the 360 game, with Lua mods. **The measurement oracle** | Needs your own 360 copy plus the 1.3 update. Not run here yet |
| [rerevved-research](https://github.com/ReRevvedRecomp/rerevved-research/tree/efbedb3a77333ac1e36c949fc619767de0677f15) | Formulas read from the 360 code, each with a confidence level | Mostly static reading, not observed play |
| [mike8699/civrev](https://github.com/mike8699/civrev/tree/e520ee08beb6760dbe9c476d63341b73f9e5a95e) | Notes on the PS3, iOS and DS versions | Its iOS combat notes differ from the 360 findings; treat as leads |
| [1.3 change list](https://forums.civfanatics.com/threads/civilization-revolution-patch-1-30-change-list.296710/) | What the patch changed | Posted October 2008, before final approval; the "misc fixes" item was not readable |
| `raw/civrev-*.md` | The community tables | No patch version stated |

## The parked gaps, rechecked
| Gap | Finding | Status |
|---|---|---|
| City growth | Food needed = factor × population. The factor is 10 for turns 0–24, 9 for 25–49, 8 for 50–59, then 6 from turn 60 (AD 1000). One flag lowers it by 2 (probably the Aqueduct); two others each cut the result by about a third. Zulu's faster growth: the larger of 20 and need − 10 | Strong, static; the flags' meanings are unconfirmed. Chris's India start fits: size 2, 1 food collected, 19 turns left at 1 a turn, so 20 (version not stated; he has CivRev2 on a tablet) |
| Settlers | Cost 20 production and 2 population, or 1 population under Republic. The city needs more than 2, or more than 1 | Strong: the code (population), the tables (price) and Chris (both, 2026-12-31) agree. Whether the price stays 20 for later Settlers wasn't stated |
| Unit rush cost | (era + 2) gold per missing production, Ancient = 0. The +50% gold bonus doubles the era part. America's half-price bonus rounds down too early: 10 gold, not 15, for a Medieval Warrior | Observed for a Warrior (America, Japan); the rest static |
| Unit sale | 1 gold per production for a single unit: Spy 25, Galleon 30. An army or fleet triples it | Strong, static; not observed |
| Combat strength | Bonus points add, never multiply. An army triples the base stat | Static |
| Combat result | Random draws remove one figure at a time. An unhurt favorite is protected by redraws: at 2:1 through turn 20, above 3:1 or 2:1 later. **Later protection favors humans:** AI defenders lose it after turn 20, AI attackers from turn 30. Separately, an attacker at 7:1 is forced to win | Static |
| Founding population | 2, plus 1 per era past Ancient, plus 1 with the new-city bonus (China; Rome in Modern). Mongol cities taken from barbarians start at 1 | Code (candidate) and Chris's recollection from play agree; the Mongol case is mainly his, though the code does give barbarian-founded cities 1 |
| Governments | Effects listed for all seven states, Anarchy included | Mostly strong |
| Resource bonuses | +2 to +4 of one yield for all 22 ([table](../../../raw/civrev-resources-fandom.md)). Founding a city on an available resource uses it up for a one-time +10 instead | Strong: the wiki and the game data agree. Chris's India start (1 food, 2 production) shows it adding to the tile's own yield; the code credits resources separately, which fits. **To test:** the code tracks which resource *types* a city works, so a second copy of the same resource may not add anything |
| AI opening tempo | Decision paths partly mapped; no timing | **Open, the biggest gap** |
| Contact immunity, empty-capital defense | Not found | Open |

**Fresh-reader check, 2026-12-31:** a separate agent compared this page with the sources. It overturned two claims ("the growth factor is unknown" and "no 7:1 rule exists"), filled in founding population, and added the human-only limits on combat protection. Both reversals were then confirmed in the source. It did not check the patch list or the steps for copying the disc.

Details: [growth factor](https://github.com/ReRevvedRecomp/rerevved-research/blob/efbedb3a77333ac1e36c949fc619767de0677f15/docs/reference/setup/scenario-era-and-pace.md) · [founding population](https://github.com/ReRevvedRecomp/rerevved-research/blob/efbedb3a77333ac1e36c949fc619767de0677f15/docs/reference/gameplay/civilization-bonuses.md) · [resources](https://github.com/ReRevvedRecomp/rerevved-research/blob/efbedb3a77333ac1e36c949fc619767de0677f15/docs/reference/gameplay/resource-definitions.md) · [growth](https://github.com/ReRevvedRecomp/rerevved-research/blob/efbedb3a77333ac1e36c949fc619767de0677f15/docs/reference/gameplay/city-growth.md) · [governments and Settlers](https://github.com/ReRevvedRecomp/rerevved-research/blob/efbedb3a77333ac1e36c949fc619767de0677f15/docs/reference/gameplay/governments.md) · [rush cost](https://github.com/ReRevvedRecomp/rerevved-research/blob/efbedb3a77333ac1e36c949fc619767de0677f15/manifests/rush-cost-producer.json) · [units and sale value](https://github.com/ReRevvedRecomp/rerevved-research/blob/efbedb3a77333ac1e36c949fc619767de0677f15/docs/reference/gameplay/unit-definitions.md) · [combat strength](https://github.com/ReRevvedRecomp/rerevved-research/blob/efbedb3a77333ac1e36c949fc619767de0677f15/docs/reference/gameplay/combat-strength.md) · [loss protection](https://github.com/ReRevvedRecomp/rerevved-research/blob/efbedb3a77333ac1e36c949fc619767de0677f15/docs/reference/gameplay/combat-loss-protection.md) · [AI](https://github.com/ReRevvedRecomp/rerevved-research/blob/efbedb3a77333ac1e36c949fc619767de0677f15/docs/reference/gameplay/ai-options.md)

## The captured tables, checked against the code
The captures stay as they are; corrections live here.

- **Unit attack and defense:** all 20 combat units match (compared by script, which also caught a planted error).
- **Civilization era bonuses:** 63 of 64 match. The research took its wording partly from community wikis, so this is weaker evidence than the unit check.
- **Resources:** all 22 match on tech, terrain and bonus (compared by script, which also caught a planted error). Each game record holds an unexplained number from 0 to 2, and the wiki's bonus is always 2 plus that number. The research repo didn't know what the number meant, so the two sources are independent.
- **Mongolia, Industrial Era, is wrong in the capture:** mountains give **+2 production**, not +2 food. The code adds it in the production routine (`0x82CF1AF0`), and CivRev2 on a tablet says the same (read by Chris, 2026-12-31; a different game, so supporting evidence only).
- **"7:1 odds always win" is supported, for attackers.** At 7 times the defense, the code forces the draw in the attacker's favor. A 4:1 version also exists for one civilization number, 13, which is Zulu; that fits their "overrun enemies more easily" bonus, though the source doesn't say so outright.

## What patch 1.3 changed
- **Modern Era city focus:** a city set to gold or science makes no production and gets extra gold or science instead. The amount isn't given.
- **AI:** less likely to attack the human, more likely to fight other AIs. AI behavior seen on other versions may not carry over.
- **Victory and trading:** the World Bank and United Nations can't be rushed; two tech-trading exploits are closed.
- **Game of the Week:** the AI gets extra bonuses from Warlord up, so don't use that mode as a baseline.

The list names no changes to unit stats, costs, growth or combat formulas. An unpatched disc should therefore still be usable to measure those.

## Next
1. Write the rules spec: each rule with its source, confidence and rounding order.
2. Build combat. The city economy has a first version: [wide-vs-tall](./tools/README.md#wide-vs-tall--first-results). It most needs a turn-by-turn comparison with a real game.
3. Get the game files and the 1.3 update from an owned disc. [Xenia's guide](https://github.com/xenia-project/xenia/wiki/Quickstart) covers the disc with an unmodified 360 and a USB drive; copying the update is unconfirmed.
4. Compare the sim with the real game turn by turn, and plant a wrong rule to see it caught.

## Tags
[games](../../../tags/games.md) · [strategy](../../../tags/strategy.md) · [game-ai](../../../tags/game-ai.md)
