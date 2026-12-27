---
status: active
created: 2026-11-08
discussion: folded-in
---
# Risk — Perfect Play vs Board Odds
> The two channels appear to disagree about Australia: Perfect Play's turtle wins 44.8%, while Board Odds calls it a trap (27.8% against ordinary players, behind South America's 41.6%). **The disagreement is a rules difference.** Perfect Play drafts territories and Board Odds deals them, and Perfect Play's own dealt-territory test drops the turtle to 24.5%. Under a deal, Australia's single entrance stops paying, and Board Odds shows its scripted follow-up into Asia costs another 8 points. The dice layer is solid on both channels: Board Odds' battle odds match the vault's exact solver to the decimal.

**Source:** [Perfect Play — "The Best Risk Strategy, Tested on 128 Million Games"](../../../raw/videos/2026-10-22%20perfect-play-risk-128m-games.md) — <https://www.youtube.com/watch?v=h5k-Q-zsa94> (8:49, 2026-10-22; auto-captions)
**Source:** [Board Odds — "Is Australia a Trap? I Played Risk 1 Million Times"](../../../raw/videos/2026-10-20%20board-odds-risk-australia-trap.md) — <https://www.youtube.com/watch?v=z9V-y4LWAjY> (25:25, 2026-10-20; auto-captions)

**Source:** [Tabletop Tested — "10 vs 10 in Risk: Who Wins? I Rolled 259 Million Battles"](../../../raw/videos/2026-11-25%20tabletop-tested-risk-10v10-259m-battles.md) — <https://www.youtube.com/watch?v=UJNmtsNqHwI> (8:14, 2026-11-25; auto-captions). Battle-level only, no strategy bots; see [its section](#tabletop-tested--three-dice-habits-and-where-they-stop).

**Links:** [Simulation channels hub](./README.md), [Risk — The Attrition Constant](../risk-attrition-odds.md), [The Multiplayer Coalition Problem](../multiplayer-coalition-problem.md), [Risk — A Violent Table](../risk-ai-violent-table.md) (two real AI games, and the test plan for the purpose-scoring engine), [`tools/risk-battle-odds.py`](../../../tools/risk-battle-odds.py)

---

## Setups

| | Perfect Play | Board Odds |
|---|---|---|
| Rules | 1993 edition; **territory draft** [0:37–0:41] | classic; **territories dealt**, 30 armies each [1:56] |
| Cards | 4, 6, 8, 10, 12, 15, then +5 [0:52] | same; "simplified a little" [22:02] |
| Fortify | limited (chain fortify tested as a variant) [5:21] | once, to an adjacent territory |
| Baseline | "regular": attacks at ≥ equal armies, finishes the nearest continent [1:44–2:01] | "opportunist": chases the cheapest continent; every bot looks up exact odds before attacking [2:44–3:51] |
| Design | 8 bots, 70 four-player tables × ~250k [2:32] | 600k random 4-of-12 games; 20k per plan vs 3 opportunists [10:13, 13:46] |
| Validation | 11 vs 10 = 56.8% from a 2003 table [1:07] | exact enumeration and a whole-battle solver to 150 armies, plus 1M-roll MC [4:32–6:23] |

## Independent check

Our [`risk-battle-odds.py`](../../../tools/risk-battle-odds.py) (absorbing Markov chain, documented on [Risk — The Attrition Constant](../risk-attrition-odds.md)) gives 5v5 **50.62%**, 10v10 **56.76%**, 20v20 **63.34%**, 9v10 **47.99%**, 13v10 **78.68%**, 16v10 **90.70%**. Board Odds quotes 50.6, 56.8, 63.3, 48, "13 for 75%" and "16 for 90%" [6:23–6:53]. Both channels' 56.8% is the same 10-rolling-armies-vs-10 case. Run 2026-11-08.

## Results

- **Perfect Play tournament (fair 25%):** Australia turtle 44.8, North America 27, South America / Blitz / Regular ~23–24, Card Hoarder 21.5, No Continents 19.5, Europe+Africa 15.6 [2:41–2:58].
- **Board Odds tournament:** North America 38.9, South America 36.7, Australia 35.6, Africa 28.6, Opportunist 26, … Europe 16.5, Random 4.7 [10:35–11:55].
- **One plan vs three baselines:** Perfect Play's regular pointed at Australia 43.8, at Europe 10.8 [3:50]. Board Odds: South America 41.6, North America 39.6, Africa 33.8, Australia 27.8, Europe 14.4, Asia 12.1 [13:49–14:32].

## Where they agree

- **Europe and Asia are the worst targets** on both channels.
- **Card hoarding costs about 1–1.5 points**, and attack-threshold or border-thickness tweaks move results by only a few points.
- **Games are short:** median 11 rounds vs half within 13.
- **Seat 1 has an edge** (stronger under a draft: 40 vs 28 at three players on Perfect Play).
- **Australia gains relative value at bigger tables** on both.

## The Australia dispute, resolved

1. **Draft vs deal.** Perfect Play: "deal the territories out … and the turtles' edge is gone. 24.5% against about 25 for each regular" [4:47–4:53]. Board Odds deals every game. Under a deal you hold all of Australia at the start only 1 time in 339 [9:21].
2. **What happens after Australia.** Perfect Play's turtle sits behind its door. Board Odds' Australia plan pushes into Asia by script; switching its second target to South America lifts it from 27.8 to 36.2 [14:57–15:20], still behind South America-first.
3. **Perfect Play's regulars may leave Australia uncontested** in the draft (they draft where they already hold most of a continent), so part of its 44.8% comes from opponents who undervalue it.

**Net:** Australia is strong when you can take it cheaply (a draft against bots that don't contest it) and then sit. Under random deals it is an ordinary continent with a bad exit.

## The axis neither channel varies: the planning horizon (Chris)

Draft vs deal settles the *channel* dispute. It doesn't touch the folk claim, because "Australia is a trap" is a claim about human tables. The difference isn't that humans are less aggressive. **Humans play the board for the long game; the bots play the next battle.** Every attack has to buy something.

- **Attacks must have a purpose.** Even at the best odds, beating another player costs a lot of armies, and everyone starts with the same number. So a player who cripples a rival can be cleaned up cheaply by a third. That is the [attrition page](../risk-attrition-odds.md)'s bystander arithmetic (a won battle costs about 85% of the attacking force), which human players run by foresight. The page itself notes it is "a snapshot of force, not a flow": it prices what a battle costs and has no income term. **The purposes below are that income term**, and the bots score neither side of the trade.
- **The purposes are lumpy, not linear:**
  - **A card:** take *one* territory a turn. Taking a second earns no second card. So the cheapest conquest of the turn (a lone army) has a purpose, and a second conquest needs a reason of its own.
  - **Reinforcements:** territories pay ⌊T/3⌋ with a floor of 3, so 3 more territories you can *keep* are worth +1 army a turn only once you hold 9 or more.
  - **A continent bonus, or breaking one:** breaking a leading threat's continent is sometimes required.
  - **An elimination:** wiping out a weak player hands you their cards, which can complete a set that restores the strength the attack cost you.
  
  An odds-greedy bot sees none of these thresholds. That fits Board Odds' finding that fight *selection* is the whole game for these bots (random fight choice drops the opportunist to 0.2%). What the bots select on is odds; humans select on purpose.
- **Breaking a continent is a declaration.** It tells the owner you are their enemy. That may be partly an emotional response, but it works as a coalition signal: retaliation and table alliances follow the attacker. Bots have no memory of who broke whom, so the attack costs them nothing past the armies.
- **Consequence for continents.** Purposeless attacks get filtered out at a human table, so continents get broken only when breaking them pays (to stop a leader, or to finish someone off). Africa, North America and even Europe hold, and over a longer game +3/+5 outclasses +2. Against odds-greedy bots, continents get broken every few turns, bonuses never compound, games end fast (median about 11 rounds), and a small continent you can actually hold wins. **At a human table, what holds a big continent is the bystander, not the border.**
- **Australia is a contested-entry asset, not a trap.** One player takes and holds it while the rest fight elsewhere: the easily defended +2 a turn is strong. Two or more fight over it while the others absorb the board: they lose. Perfect Play's two-turtle run is this case (8% per turtle, 42% per regular).
- **The single entrance protects you most early.** Human players often don't hold borders at all; they consolidate the whole stack to attack. And because matched stacks of 12+ favour the attacker, a bigger border is *easier* to break. One door matters most while stacks are small, so Australia's defensive edge shrinks as armies grow. Board Odds' bonus-per-border ratio (below) is a small-army metric.

**Implication for the bots:** score each attack's purpose (the card, a reinforcement threshold, a bonus gained or denied, an elimination's cards) against its cost relative to the largest bystander, and remember who broke whose continent. That engine should move continent values toward the human ranking, and the test would separate "Australia is strong" from "Australia is strong against opponents who attack without a reason."

## Other findings

- **Multiple turtles self-destruct.** Two turtles and two regulars: 8% per turtle, 42% per regular. Four turtles: median game 182 rounds [4:21–4:44].
- **The tuned Perfect Play player** (Australia, 5:4 attacks, hunts card holders) wins 48% against three regulars, but a lone regular wins 82% against three copies of it [6:36–7:20].
- **Board Odds' fight-choice ablation:** choosing fights at random (from those with at least 3-in-10 odds) drops the opportunist to 0.2% [16:26–17:53]. Fight selection is the whole game for these bots.
- **Bonus per border territory** (Board Odds): Australia 2.0, North America 1.67, Asia 1.4, Europe 1.25, South America and Africa 1.0 [7:20]. South America ranks fifth on that ratio yet first in results, so the ratio alone doesn't explain the ranking; neither channel says what does.

## What both channels missed

Measured against the vault's [Risk — The Attrition Constant](../risk-attrition-odds.md). **Chris: the bystander is everything.** Both channels' bots attack whenever the odds favour them, and neither asks who benefits from the fight.

- **The bystander problem.** A won battle costs about 85% of the attacking force. In a symmetric 3-player standoff, the winner falls to 13.6% of the board's force while the player who stayed out rises to 86.4%. Attacking without falling behind a bystander needs **1.853×** the defender's stack. An engine that picks its battles (attack where it improves its standing, conserve where it only feeds a third player) is what these bots lack, along with diplomacy.
- **Restraint fades as players drop out.** With three equal players, holding back is rational. With two left, an attack needs 117% of the defender's stack before it improves the attacker's standing. Neither channel looks at that phase change.
- **Cashing cards early is an artifact of the table.** Both channels find "cash in as soon as you can" best, and hoarding costs 1–1.5 points. At a table of aggressive bots, cards are worth most immediately. Where players conserve and pick battles, card timing becomes a decision, not a reflex.
- **Garrisons.** Interior garrisons should be **2, never 3**: the second army buys the defender's second die, and the third buys nothing. Neither channel tests garrison size.

**Where the vault agrees with them:** big borders buy little. Perfect Play's all-to-borders bot scores 24 against 25.7 for none, and Board Odds finds thick borders cost about a point. The attrition page calls matching an escalating border "the most expensive way to stay unprotected."

**Unreconciled:** Perfect Play's best attack ratio is 5:4. The vault's break-even for even battle odds is A/D ≈ 0.85, and its threshold for not falling behind a bystander is 1.853×. The 5:4 rule sits between them, which suggests the bots' tables reward winning fights more than winning the board.

## Tabletop Tested — three dice habits, and where they stop

A dice-level video: single battles plus one chained Australia test, no strategy bots. **Chris:** a Monte Carlo of 259 million battles is unnecessary when the chain is exact, but the habits it lands on are good. Every number it quotes reproduces exactly on [`risk-battle-odds.py`](../../../tools/risk-battle-odds.py) (run 2026-11-29), so the Monte Carlo is sound, just redundant.

| Claim | Video | Exact |
|---|---|---|
| Losses per 100 rolls of 3v2 / 2v2 / 3v1 (attacker–defender) | 92–108 / 122–78 / 34–66 | 92.1–107.9 / 122.1–77.9 / 34.0–66.0 |
| 10 v 10, all ten rolling / a stack of 10 (9 roll) | 57 / 48 | 56.76 / 47.99 |
| Even stacks of 5 / 12 | 36 / 51 | 35.86 / 50.65 |
| Stack needed for 90% vs 5 / vs 20 | 11 / 28 | 11 (91.6%) / 28 (90.5%) |
| Stack of 3 / 4 attacking 2 | 36 / 66 | 36.27 / 65.60 |
| Stack of 10 v 10, defender always rolls 1 die | 82 | 82.36 |
| Stack of 11 v 10, stop once down to two dice | 48 vs 57, saves < 1 army | 47.85 vs 56.76, saves 0.76 |
| Australia, 12 vs door (5+1+1+1) / spread (2×4): takes all | 70 / 61 | 70.29 / 60.83 |

**The habits, against the vault:**

- **Count the army that stays home** and **roll two dice on defence**: both already covered, and both stated in the vault's numbers.
- **Start with four against two, to get the third die**: correct, and the same fact as the next point.
- **Stop at two dice.** The video tests only a fixed rule. **Chris: if the territory is worth the risk (it kills a player, it earns the card), you push on**, so the rule isn't flat. Solved as a decision on the [attrition page](../risk-attrition-odds.md#when-to-stop-attacking--the-battle-as-a-decision), it is a gradient. With two attacking armies left, pushing on pays if the territory is worth 1.4 armies against 2 defenders, 2.5 against 3, 6.7 against 4 and 29.5 against 6. The flat habit is the worthless-territory row. With a bystander, every threshold rises.
- **"Keep your armies together so big attacks keep rolling three dice."** Right, but for a different reason than the video gives. Concentration buys **no** attrition efficiency (Risk is [Lanchester-linear](../risk-attrition-odds.md#the-design-result-risk-is-lanchester-linear)), and it buys nothing defensively past 12 v 12. **Chris: it is mobility.** A strike that takes out a player must reach their last territory in one turn, and only one stack, plus the turn-in armies, carries that far. [Exact chain](../risk-attrition-odds.md#concentration-buys-reach-not-force): two 6-stacks take about as many 1-army territories as one 12-stack (5.9 against 6.9), but never get 6 deep, where the 12-stack does 82% of the time. The count is linear and reach is a threshold. The exception is a weak player spread across the map, who forces you to spread to meet them. (The video's "bigger battles need a smaller edge" is a separate effect, lower variance, since spread grows only as √D.)
- **Door stack or spread: decide what you're saving.** This is the video's best point, and it is new to the vault. Spreading denies the sweep; the bonus is a weakest-link good that only the door protects. Folded into the [garrison section](../risk-attrition-odds.md#interior-garrisons-the-folk-advice-is-half-right-and-the-half-is-2-never-3).

**Where it stops (N ≥ 3).** The video names its own limits (one turn, no cards, no reinforcements, no deals). It never prices a garrison's **mobility**, which is the vault's and Chris's argument against two-deep interiors: armies spread across a dozen territories can't be reassembled with one fortify. So "spread out" is a good answer to *this turn's* sweep and a bad standing posture. Like the other two channels, it never asks who gains from the attrition. At least it shows *why* the one-battle habits are only defaults: each is optimal for k = 1, and a third player is what changes k.

## Caveats

- No alliances, truces or ganging up on the leader on either channel, and a visible Australia stack is exactly what a human table gangs up on.
- Perfect Play's attack rule counts armies rather than using odds, and its turtle's "big edge" is never quantified.
- Board Odds' plans follow fixed target lists.

## Open Questions

- Does the [attrition page](../risk-attrition-odds.md)'s "stability decays as players are eliminated" show up in these channels' game-length data?
- South America vs Australia under a draft with odds-aware opponents was never run by either channel.
- Does a purpose-scoring engine (attack only for a card, a reinforcement threshold, a bonus gained or denied, or an elimination's cards, costed against the largest bystander) reproduce the human-table ranking, with Africa / North America / Europe holding and outscoring Australia over longer games?

## Tags

[games](../../../tags/games.md) · [simulation](../../../tags/simulation.md) · [game-theory](../../../tags/game-theory.md) · [youtube](../../../tags/youtube.md)
