---
status: active
created: 2026-12-26
---
# Risk — A Violent Table, Measured Turn by Turn
> Six chatbots played full games of Risk on video, and two were read off the frames battle by battle. In game 1 (56 turns, 209 battles, assigned personas) **nobody could hold anything:** 22 of 37 continent holds were broken before they paid, and 29% of captured territory was gone by its captor's next turn. **Chris:** at a table this violent, theory takes a back seat. The one player conserving armies was broken by an aggressor who paid nothing for it. In [game 2](#a-second-game-without-personas) (47 turns, 192 battles, no personas) the conserver stopped conserving. [Replaying game 1](#game-1-replayed-with-a-pricing-player) with a player that prices its moves gained about 4 win-chance points a turn, most of all on two missed kills. Two games are hypotheses and a test fixture, not a result.

**Source:** AI Play Games, "ChatGPT vs Claude vs Gemini vs Grok in Risk" (2026-12-09) — <https://www.youtube.com/watch?v=0MUsy_0896A>

**Links:** [Risk — The Attrition Constant](./risk-attrition-odds.md) (the bystander arithmetic), [Risk — Perfect Play vs Board Odds](./sim-channels/risk.md) (attacks need a purpose; the engine this could test), [The Multiplayer Coalition Problem](./multiplayer-coalition-problem.md) (why a leader should be ganged up on), [`tools/risk-battle-odds.py`](../../tools/risk-battle-odds.py), [risk-table-lab](../../projects/risk-table-lab/README.md) (the engine built from these games, and what it taught)

---

## Game 1, with personas

Players had assigned personas (Claude the Economist, Grok the Emperor, and so on), and dice used the app's "Balanced Blitz" odds, which favour a strong attacker (3 against 1 shows 89%, true dice 75%). Grok won on turn 56. Losses ran close to average for everyone, so dice did not decide it.

| Player | Attacks per turn | Captures still held at own next turn | Continent income collected |
|---|---|---|---|
| Grok (won) | 4.7 | 50 of 56 | 31 |
| DeepSeek | 4.8 | 32 of 51 | 8 |
| GPT | 3.6 | 28 of 42 | 4 |
| Muse | 3.1 | 11 of 24 | 0 |
| Gemini | 1.5 | 4 of 5 | 0 |
| Claude | 1.0 | 3 of 3 | 2 |

DeepSeek attacked as often as Grok. Grok's captures lasted.

## Lessons (Chris)

- **Violence has a price even when each fight is cheap.** Attackers lost 136 armies and killed 318, so the battles themselves were good trades. The waste was in what they bought: ground and bonuses that were gone a round later.
- **Let someone else do the deed.** A continent only has to be broken before its owner's next turn. Of 23 breaks, 13 came with another player still to move first, and in 7 of those that player already bordered the continent. The counter-risk: here nobody could count on the next player to do it.
- **Conserving only works if aggression is punished.** Claude attacked once a turn and led on turn 20. Grok broke its 10-army stack on turn 21 for 8 armies. The only reply was one army lost on turn 24. The attrition page's brake (a winner is weakened, a bystander cashes in) never engaged.
- **Hold cards when strong, to look weaker.** If you lead and can't turn more armies into something, an unplayed set is strength that doesn't show on the map. Fixed sets don't grow, so concealment is the reason, not a better payout. Do it when weak and you are likely to be killed for the cards. Limits: a hand of five forces a trade, and card counts are public.
- **Schrödinger's armies.** Armies in cards can land anywhere, but armies on the board can do real things. A good player counts cards in hand, so holding them adds risk and uncertainty that can throw off the balance, which a fixed-set game with conservative players often needs. [The odds](#what-a-card-counter-can-know) are below.
- **Finish the kill.** On turn 49 DeepSeek had three single-army GPT territories left, 5 cards at stake and about 73% (true dice) to finish. It attacked elsewhere. GPT cashed the cards, and four turns later its attack left DeepSeek open to Grok.
- **After a big gain, consolidate.** Muse led after two eliminations (30 armies, turn 28), had Asia in reach on turns 28 and 32, finished neither time, and was down to 12 by turn 33.

## Game 1 replayed with a pricing player

**Method (2026-12-28).** The lab's player was put in the model's seat on all 56 recorded turns. It prices each possible move by its own estimated chance of winning, counting what the attack hands to the players who stay out of it. Each move, the model's and ours, was re-rolled 400 times with app-like dice, and bots then played the game to the end. The score is how often that seat won, so neither lucky rolls nor our own price does the judging.

| Win-chance points gained per turn over the model's move | Violent bots | Independent bots |
|---|---|---|
| All 56 turns (models average about 28%) | 4.0 ± 3.0 | 4.1 ± 2.2 |
| Without the two biggest turns | 2.7 ± 2.5 | 3.2 ± 1.9 |
| Never attacking instead | −3.0 ± 3.9 | −4.6 ± 2.3 |

An earlier run of 200 replays on other dice gave 2.6 ± 3.0 and 3.5 ± 2.6. Our move was better by 3 points or more at both tables on 15 turns, and worse at both on 3.

**The missed kills.** The two biggest gains were both chances to eliminate DeepSeek:

| Turn | DeepSeek had | The model did | Win chance, model's move | Win chance, going for the kill |
|---|---|---|---|---|
| 21, Grok | 4 armies | hit Claude's 10-army stack | 13% / 15% | 42% / 36% |
| 25, GPT | 7 armies | took South America | 24% / 21% | 70% / 55% |

(Violent / independent bots.) Our player aimed at 12 eliminations across the 56 turns, the models at 5.

- **A kill can also be a trap.** On turns 39 (DeepSeek) and 45 (Grok) the model's move was better. Our player chased an elimination across the whole map. Grok's real turn 45 scored 81% / 75%, against 68% / 56% for ours.
- **No gang-up on the leader.** 48% of our battles hit the strongest rival, against 49% of the models'.
- **Chris:** probably good enough in practice, since the game has enough variance that perfect play may not be needed. On a full map an eviction rarely comes at once: a position is picked away over several turns. That fits both missed kills, but was not tested.

**Limits:** one game, finished by bots rather than chatbots, with no alliances. Neither side re-plans after bad dice, and the model's move is the battles it really fought, so its real rolls partly shaped it. Gains start from the real board each turn and do not add up to a game result. Game 2 was not run. The code is in [`risk-table-lab`](../../projects/risk-table-lab/README.md).

## A second game, without personas

**Source:** AI Play Games, "ChatGPT, Claude, Gemini & Grok Fight Over a Castle in Risk" (2026-12-19) — <https://www.youtube.com/watch?v=yqIp6TLmgRk>

Same app and card rules, but a castle map with 14 small regions, and each model wrote its own playbook instead of getting a role. Kimi won on turn 47 and made all five eliminations.

| | Game 1 (personas) | Game 2 (none) |
|---|---|---|
| Claude, attacks in first four turns | 4 | 11 |
| Grok | 8 | 6 |
| GPT | 10 | 6 |
| Gemini | 6 | 6 |
| Region holds paid, rounds 1 to 4 | 2 of 7 | 16 of 26 |
| Region holds paid, later | 13 of 30 | 24 of 54 |
| Captures still held at own next turn | 71% | 71% |
| Breaks with another player still to move first | 13 of 23 | 26 of 48 |

- **The conserver looks like the role, not the model.** Without "Economist", Claude broke 12 region holds, second only to Kimi. This fits Chris's hunch that the persona was counterproductive, but does not prove it: the map, two opponents and the GPT version also changed.
- **Breaking bonuses others could have broken happened just as often without personas,** so the personas are probably not the cause.
- **Hold cards when strong: one supporting case.** Kimi made 5 attacks in four turns with 13 armies parked and 4 cards in hand, then 68 in its last seven. Claude, holding 5 cards on 11 thin territories, was killed for them.
- **A failed kill arms the next player.** On turn 25 GPT spent its cards to finish Gemini and lost the last fight, 2 against 1. Kimi took the kill, cashed the cards and eliminated GPT in the same turn.
- **Was the attempt sound?** Chris: you can do it all right and the dice betray you. The odds mostly agree: 36% on true dice from the start, better under blitz. The last useful exit was before the 12-against-8 fight. After it, Kimi would finish Gemini about 92% of the time anyway. Attacking first with 3 idle armies next to that stack would have lifted 44% to 53%.

## What a card counter can know

Hand sizes are public, contents are not. Fixed sets, the three types equally likely, +2 territory bonuses left out:

| Cards held | Chance of a set | Average worth |
|---|---|---|
| 3 | 33% | 2.9 |
| 4 | 78% | 6.4 |
| 5 | 100% (forced trade) | 8.5 |

At three cards the hand is usually worth nothing, but about 8.7 when a set is there. At five, only the size and the landing spot are still unknown. The price: armies in cards guard nothing while they wait, and a killer can capture them.

## Against the coalition thesis

The [coalition page](./multiplayer-coalition-problem.md) says fixed-set Risk should deadlock, because players gang up on the leader. Game 1 ended in 14 rounds, game 2 in 11. The gang-up did cut down Muse and DeepSeek. It failed on Grok, the last leader: GPT was allied with Grok from turn 33 and spent turn 53 on DeepSeek while trailing Grok 58 to 19 (armies + next income + card value). That fits the page's own account of how such games end: by persuasion or error, not by ideal play. Hidden cards suggest another way out of the deadlock: nobody can do the exact math, so someone has to act on a guess. Neither game tests this, since both tables were aggressive.

## Testing it in play

Each game is one JSON file (kept locally, not in this repo): board, cards, orders and losses for every turn. They give an engine something to be checked against before any bot result is believed.

1. **Engine check (done):** replay the recorded turns of both games and require the same board after each. Both pass.
2. **Conserver vs violent table:** at what share of aggressive players does conserving stop paying?
3. **Wait to break:** break a continent now, or only when no later player can.
4. **Hidden strength:** hold sets while leading, against opponents who judge threat by armies alone, then by armies plus average card value. Run it at a conservative table and a violent one. Prediction: holding pays best where nobody hunts for cards. Also check whether holding breaks a conservative deadlock.
5. **Same positions, other choices** ([game 1 done](#game-1-replayed-with-a-pricing-player), all turns): play on from game 1 turns 21, 45 and 49, and game 2 turn 25, with the alternative move.
6. **Persona alone:** same map, seats and models, with only the role changed.

**Reuse check (2026-12-26):** Board Odds says its Risk code is linked, but its video description has no link. Three public Python engines looked at (RLRisk, pyrisk, pyLux) are small hobby projects; none was run or checked for fixed sets and alliances.

## Caveats

- Two games that differ in more than personas, so neither can separate persona from map, seat or opponents.
- In game 2, four region bonuses are estimates. The table above does not depend on them.
- "In reach" is an estimate from average losses, not exact odds.

## Open Questions

- At what level of table aggression does conserving armies stop being the best policy in Risk?
- Does holding a completed fixed set while leading lower the number of attacks a player receives?
- When a rival's continent must be broken, how often does waiting for a later player actually get it broken?

## Tags

[games](../../tags/games.md) · [game-theory](../../tags/game-theory.md) · [strategy](../../tags/strategy.md) · [ai](../../tags/ai.md) · [youtube](../../tags/youtube.md)
