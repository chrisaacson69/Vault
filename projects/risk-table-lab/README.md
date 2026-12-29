---
status: active
created: 2026-12-28
---
# risk-table-lab
> A small Risk engine built to answer one question from a recorded game: can a careful player survive a violent table? It became a study in how to tell whether an AI-built player is any good.

**Logical name:** `risk-table-lab` · **Sibling path:** `../risk-table-lab`
(resolved via [`.claude/local-paths.md`](../../.claude/local-paths.md)) · **Remote:** none, local commits only ·
**Stack:** plain JavaScript (engine, solvers, network, playable board), some Python for fitting

**Links:** [Democracy 3 project — why, findings, lessons](../democracy3-solver/README.md), [What Keeps Coming Up — lessons across projects](../../method/lessons-across-projects.md), [NA1 project — why, findings, lessons](../game-annotation/nes/na1/README.md), [Risk — A Violent Table](../../research/gaming/risk-ai-violent-table.md) (the recorded games and the full replay results), [The Multiplayer Coalition Problem](../../research/gaming/multiplayer-coalition-problem.md) (the stall this tests), [Risk — Perfect Play vs Board Odds](../../research/gaming/sim-channels/risk.md) (how other Risk runners do it), [When There Is No Oracle](../../method/lest-testing-vs-re-rules.md)

## Why it exists
Chris went through a six-chatbot Risk game battle by battle. The one player saving its armies was broken by an aggressor who paid nothing for it. He expected a careful player to last at such a table, unless everyone ganged up on it, and wanted to test that in play instead of arguing it. He also named the trap to avoid: tuning a player to beat one particular set of opponents, which he had seen most Risk simulations do.

## What it found
- **Careful play came out of self-interest.** With no "conservative" setting, a player that prices each move by what it returns ended up picking its fights, and won more than its share at violent tables.
- **Three equal players stall.** On a tiny map solved exactly, nobody attacks until someone leads by about half. Then the others mostly hit the leader, with no alliance rule in the code.
- **That has not carried over to the full board.** Pricing what bystanders gain, then looking up to four rounds ahead, produced no clear ganging up there.
- **A network taught itself two-player Risk.** Where the exact answer is known, its win chances are off by about 1 point. On the full map it is level with the hand-built pricing or slightly better: 50 to 55% on ordinary deals, 47 to 60% on close late boards. It does not solve Risk.
- **In the recorded game,** the pricing player's moves were worth about 4 win-chance points a turn more than the chatbots' (about 3 without the two biggest gains, both missed kills).

Open: why the player still misses some strong plays, three-player networks, and cards in the solved maps.

## What it taught about working with AI
| Lesson | What happened here |
|---|---|
| **Naming a trap does not keep the AI out of it.** Review the approach, not just the results. | Told not to tune to one table, the AI rotated opponents and still built players with traits to race. Chris rejected it: that ranks the settings, not the moves. |
| **Build a small version where the truth is known.** | A four-territory map can be solved exactly. Players there are scored by the win chance they give away each turn, which a win count hides. |
| **Check what the number measures.** | With five aggressors and one careful player (app-like dice), "an aggressor won" 52% of games, which sounds like an even fight. Each aggressor won about 10%, the careful one 48%. |
| **Change one part at a time.** | The network replaced the price and kept the same move search, so the races compare judgement and nothing else. |
| **Give the judge no stake in the answer.** | Moves were scored by playing games out with other bots, never by the price that chose them, then repeated on fresh dice. |
| **Keep the failures and corrections.** | An early sign of ganging up turned out to be players wanting the centre territory. The correction sits beside the claim. |
| **Measure the cost before ruling something out.** | Chris doubted there was enough computing power to train a network. Twenty minutes on a desktop processor was enough to match the hand-built pricing with two players. |

The human part was choosing the question, rejecting the first design and knowing what real tables do. The AI part was building the engine, solvers and tests quickly enough that wrong ideas were cheap to drop. That is the split described in [The Cyborg Model](../../research/cyborg-model.md).

## Tags
[games](../../tags/games.md) · [game-ai](../../tags/game-ai.md) · [game-theory](../../tags/game-theory.md) · [machine-learning](../../tags/machine-learning.md) · [methodology](../../tags/methodology.md) · [javascript](../../tags/javascript.md)
