---
status: active
created: 2026-12-26
---
# Risk — A Violent Table, Measured Turn by Turn
> Six chatbots played one full game of Risk on video: 56 turns, 209 battles, fixed card sets. Every battle was read off the frames. **Nobody could hold anything:** 22 of 37 continent holds were broken before they paid, and 29% of captured territory was gone by its captor's next turn. **Chris:** at a table this violent, theory takes a back seat. The one player conserving armies was broken by an aggressor who paid nothing for it. It is one game, so this page is a set of hypotheses and a test fixture, not a result.

**Source:** AI Play Games, "ChatGPT vs Claude vs Gemini vs Grok in Risk" (2026-12-09) — <https://www.youtube.com/watch?v=0MUsy_0896A>

**Links:** [Risk — The Attrition Constant](./risk-attrition-odds.md) (the bystander arithmetic), [Risk — Perfect Play vs Board Odds](./sim-channels/risk.md) (attacks need a purpose; the engine this could test), [The Multiplayer Coalition Problem](./multiplayer-coalition-problem.md) (why a leader should be ganged up on), [`tools/risk-battle-odds.py`](../../tools/risk-battle-odds.py)

---

## The game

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
- **Finish the kill.** On turn 49 DeepSeek had three single-army GPT territories left, 5 cards at stake and about 73% (true dice) to finish. It attacked elsewhere. GPT cashed the cards, and four turns later its attack left DeepSeek open to Grok.
- **After a big gain, consolidate.** Muse led after two eliminations (30 armies, turn 28), had Asia in reach on turns 28 and 32, finished neither time, and was down to 12 by turn 33.

## Against the coalition thesis

The [coalition page](./multiplayer-coalition-problem.md) says fixed-set Risk should deadlock, because players gang up on the leader. This game ended in 14 rounds. The gang-up did cut down Muse and DeepSeek. It failed on Grok, the last leader: GPT was allied with Grok from turn 33 and spent turn 53 on DeepSeek while trailing Grok 58 to 19 (armies + next income + card value). That fits the page's own account of how such games end: by persuasion or error, not by ideal play.

## Testing it in play

The full record is one JSON file (kept locally, not in this repo): board, cards, orders and losses for every turn. It gives an engine something to be checked against before any bot result is believed.

1. **Engine check:** replay the 56 recorded turns and require the same board after each.
2. **Conserver vs violent table:** at what share of aggressive players does conserving stop paying?
3. **Wait to break:** break a continent now, or only when no later player can.
4. **Hidden strength:** hold sets while leading, against opponents who judge threat by armies alone, then by armies plus cards.
5. **Same positions, other choices:** play on from turns 21, 45 and 49 with the alternative move.

**Reuse check (2026-12-26):** Board Odds says its Risk code is linked, but its video description has no link. Three public Python engines looked at (RLRisk, pyrisk, pyLux) are small hobby projects; none was run or checked for fixed sets and alliances.

## Caveats

- One game, with personas that may have pushed players into bad moves. It cannot separate persona from position.
- "In reach" is an estimate from average losses, not exact odds.

## Open Questions

- At what level of table aggression does conserving armies stop being the best policy in Risk?
- Does holding a completed fixed set while leading lower the number of attacks a player receives?
- When a rival's continent must be broken, how often does waiting for a later player actually get it broken?

## Tags

[games](../../tags/games.md) · [game-theory](../../tags/game-theory.md) · [strategy](../../tags/strategy.md) · [ai](../../tags/ai.md) · [youtube](../../tags/youtube.md)
