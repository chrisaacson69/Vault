---
status: active
created: 2026-12-15
published: true
layout: layouts/page.njk
title: "The Phase-Agnostic Engine — One Evaluation Across Every Time Scale"
---
# The Phase-Agnostic Engine — One Evaluation Across Every Time Scale
> A chess engine does not split the game into opening, middlegame and endgame, yet it balances the present against the future at every move. It does this by computing phase *from the position* as a continuous weight, and by pricing the future in present-tense features of one currency. Applied to NA1, the phases the sim keeps finding (the second fief, the 50% threshold, the 9-fief cycle) become checks on a single evaluation rather than modes to program. The open question is the currency: Chris's observation that the economy was bought at the expense of conquest, with the clock real, points to **time**.

**Links:** [Board-Game Simulation Channels](./sim-channels/README.md#thesis--chess-not-chutes-and-ladders) (the thesis this extends: chess, not chutes and ladders) · [The Multiplayer Coalition Problem](./multiplayer-coalition-problem.md#phase-decomposition--a-tractable-approximation) (the phase-decomposition proposal this revises) · [NA1 Turn Economy](./na1-turn-economy.md) (the winning position, the harvest as the economy) · [The MIRR 4X Framework](./mirr-4x-framework.md) (one rate across time) · [Randomness as Termination (N≥3)](./n3-termination-and-randomization.md) · [The Margin Sets the Intelligence](./margin-sets-player-intelligence.md) · [Act, Commit, Price, Constrain](../philosophy/dynamics/act-commit-price-constrain.md) (the time scopes: one currency across them, not one plan)
**Grounding:** chess technique from the Chess Programming Wiki ([Tapered Eval](https://www.chessprogramming.org/Tapered_Eval)) and [Wikipedia: Quiescence search](https://en.wikipedia.org/wiki/Quiescence_search) / [Horizon effect](https://en.wikipedia.org/wiki/Horizon_effect). NA1 figures are from the [`na1-decompiler`](https://github.com/chrisaacson69/na1-decompiler) repo's `docs/synthesis-frontier.md` (entries cited as #N), measured in the ROM-checked sim. The mapping is Chris's question and a discussion of it (2026-12-15), not a built player.

## Chris's question
Monte Carlo tuning of fixed-rule players finds the best *average* move, and the best move depends on the position. Splitting NA1 into opening, middle and endgame helped because the needs vary over time. But a chess engine, books and tablebases aside (they add Elo; they are not the engine), does not split the game, though piece values and positional needs change. It handles every time scale as one. What can we learn?

## What the engine actually does
1. **Phase is a number read off the position.** A tapered eval keeps a middlegame and an endgame score for each term and blends them by a phase value computed from the material left, to remove the discontinuity a mode switch would cause. Phase lives *inside* the evaluation; nothing upstream asks which phase it is.
2. **The future is priced in the present.** The evaluation scores durable features (material, pawn structure, king safety) that predict outcomes; search handles the near term exactly; everything is one currency. No term looks at the future directly.
3. **The horizon is handled by extension, not by length.** Quiescence search keeps searching unstable lines (captures pending) until they settle, because a fixed depth stops mid-exchange (the horizon effect, named by Berliner, 1973).
4. **The plan is re-searched every move.** The principal variation orders the next search; it never commits the engine.

## Mapped onto NA1
| Engine idea | NA1, already found | What it suggests |
|---|---|---|
| Phase computed from position | #158: a wasted attack costs 16 / 8 / 4 seasons at 1 / 2-4 / 5-8 fiefs held, under a year from 9 on, a tapered weight; #156: the winning threshold is a place reached, not a date | Keep the phases as tests: one evaluation should reproduce them with no phase logic coded in |
| One currency | MIRR with r = the pace of the game; #156's V = P(win \| age, harvest share) | Choose the currency deliberately (below) |
| Opponent replies in the tree | The ev player's long horizon got worse while it "held the world still", better once the neighbours grew (44 → 53 of 600) | The far end of a horizon is only as good as the opponent model there |
| Quiescence | MIRR "does not see past the horizon of one conquest"; #157-#158: about one conquest in five is lost within a year | Value a conquest only after its retake window settles |
| Re-search every move | #144: the campaign keeps the fiscal year, the ladder keeps the present | The plan orders moves; it does not own the turn |
| Saturating score | The ev player's survival score was "blind exactly where the position is safe" | Search in a currency that does not saturate |

**Where the analogy breaks, mostly in NA1's favour.** The opponent is not adversarial: the sim runs the ROM's AI exactly, and it does not gang up (#157). The search is expectimax over a known stochastic policy, closer to backgammon than to chess, and the N≥3 coalition problem largely does not arise. Against that, the branching factor (a command per fief per season) rules out deep search, so the evaluation carries the weight; the hand-written rules (the reader, the ladder) are better read as move ordering than as the decision.

**The Monte Carlo point, sharpened.** Engines are tuned by Monte Carlo too (self-play test farms). What differs is what gets averaged: a fixed rule averages the *decision*; a tuned evaluation averages the *judgment*, which still decides per position. And tuning against your own field is overfitting for the YouTube bots, but not in NA1, where the field is the ROM's AI, i.e. the real game.

## The currency (under discussion)
Harvest share is the best position measure found (#156: Brier 0.147, against 0.154 for fiefs held), yet past 50% of the board's harvest the game is technically won and still converts slowly: won games unify a median **10 years** later (quartiles 8 / 13), and **384 of the 386** that lose lose to the lord's age. Meanwhile the levers that moved results were tempo: each year sooner to the second fief is worth **+2.54 win points** (#142), and #158's decision rule is written in seasons. Chris (2026-12-15): *part of the issue early on was focusing on economy at the expense of conquest, as the clock is real.*

**Proposal: the currency is time.** Let T be the seasons to unification from a position (∞ if we are invaded) and D the seasons the lord has left. Then **P(win) = P(T < D)**, and every quantity becomes a statement about T:
- harvest, men and fiefs are material: worth exactly the seasons they take off T;
- the milestones are where T falls steeply: the second fief, and the 9-fief point where the conquest cycle drops under a year;
- survival is the T = ∞ tail, so the early game's invasion risk and the late game's clock are one term, tapering by itself as the tail thins;
- economy at the expense of conquest is material bought while T grows: in chess terms, grabbing pawns while the mate drifts past the fifty-move rule (distance-to-zeroing, not material, is what a clocked endgame minimizes).

The score stays **% win, not the fastest win** ([Act, Commit, Price, Constrain](../philosophy/dynamics/act-commit-price-constrain.md)): time is the *unit* the features are priced in, and P(T < D) is the score. Minimizing E[T] alone would trade the ∞ tail for speed. The two agree past the threshold, where that tail is nearly empty (2 of 386 losses were not the clock), so there the score is governed by T and **conversion technique is speed**. Early on they part, and the tail dominates.

**The scopes do not merge; the currency does.** The time-scopes page holds that improvement sharpens each scope and never merges them. A chess engine agrees: the move acts, the evaluation prices, the rules and the clock constrain, and the evaluation is the bridge, as MIRR is in NA1. "One across all time scopes" is one *currency* across them, not one plan.

## Books and the database
- **Opening books:** the searched openings for the hard starts (Hatakeyama, Saito, #45-#47, #149) are books in the chess sense: positions solved offline by search, played by lookup.
- **The endgame database:** past the threshold the opponent is weak, does not coordinate, and the hold line holds against any number of neighbours once met (#157). So the endgame may be a *scheduling* problem (conquest order and parallel fronts over the map's graph) rather than a search, and solvable as one. Whether the 10 years are serial is unmeasured.

## Discussion, 2026-12-15 — the score, T, and the endgame
- **The lord's death is a known deadline, not a lever.** The death roll starts at 70 and is front-loaded (69-79, Chris). Taking more chances with an old lord is right only where P(T < D) is low, the "pull the goalie" case. But improving early T moved the age losses with it (Chris), so the old-lord losses are mostly slow years 1-10. Parked; if wanted, derived from the death roll, not raced.
- **Today's T table is an upper bound.** It records how fast *our current player* converts, not how fast the position allows: better play only shortens T. Used as the evaluation it must be re-measured as the player improves (the self-play loop), and its bias is not uniform. If our endgame is relatively weaker than our opening, the table undervalues reaching the threshold.
- **Measure ΔT by stage.** Two of Chris's complaints have one cause. Real findings fail the error bars because the win rate is a noisy, distant metric (the second fief reads at z +24 where wins read z +1 to +2; [Derive or Measure](../philosophy/epistemology/derive-or-measure.md)). And early gains hid late losses because nothing credited a change at the stage it happened. Summing ΔT over stages (to the second fief, to 9 fiefs, threshold to unification) catches both.
- **The front-and-reserve rule stands** (Chris). Even in ideal conditions the empire is a front line with empty back fiefs, so a breach is a disaster (plague weakens a front fief, and the enemy walks in). Men hired one step behind the front paid: they stop breakthroughs and fill gaps. The same reserve feeds the endgame's overwhelming attack.
- **Bullying is trading down when ahead.** Full-strength attacks three seasons in four cost many men, but a small share of a near-winning empire's recovery and a fatal share of one fief's. Early there is economy for one attack, so concentration of force wins; late the trade favours the bully. One calculation whose sign flips with position, i.e. a tapered weight. It pays only if no third party collects the losses (#157). The target's recovery is derivable, not raced: the AI recruits on a schedule, below min((year − 1559) × 40, cap) men, with probability (skill + 3)/10, hiring at most half its gold surplus, up to (year − 1559) × 100 men (frontier, the ev player's growth model).
- **We bully because we cannot save** (Chris). The header caps each fief's men, so one big strike cannot be saved for; at the caps the choice is catching up on soft skills (training, morale: we trail, as #140 found men cheaper per unit of odds) or attacking again and accepting the losses. Time pressure and the economy favour men. Why it holds: at the cap gold is not scarce, turns are, so both options are priced in seasons; and losses free header room to rehire, while every rehire blends the army toward the recruit's stats (skill rng(20)+60, morale rng(20)+40, arms rng(10)+50, `apply_hire_unit_stats` $8BF4). Training spent on an army about to be traded and refilled is spent on men who are leaving; a bully army sits near the recruit mean whatever it trains. Open: the turnover rate at which training stops paying.
- **Rare edges and win-more** (Chris). Our men sit at base stats (morale kept 55+ against revolts), so replacements match the army. Late game rice is the surplus. In a maxed fief with no one to ship to, rice to the men is free morale: the turn and the rice are otherwise wasted. It tested null because it fires too rarely to move the win rate, *a flaw in our testing*. Three fixes in this frame: (1) measure a rare rule **where it fires**, paired on those states, in ΔT, not diluted across whole games; (2) a move that is free (dominates the idle turn) is accepted by **derivation plus a non-regression check**, as engine test farms accept simplifications that do not lose; (3) a free turn must be checked against the turn's other uses: #83-#84 found rice Sends from maxed fiefs took the turns those fiefs would spend marching men to the front (`depot_move`), costing wins two years later. The order is a move-ordering list: hire, march men forward, ship rice to an unmaxed fief, then rice to the men.
- **A live test of the score question.** `GATE_SCOPE` reached unification about a year sooner in games both arms won but won no more, because old-age losses stalled at the same depth (8.93 against 8.95 fiefs). Under E[T] that is a gain; under P(T < D) it is correctly neutral. Win-more under one score is real under the other, so the choice of score decides which small edges count.
- **Target selection is the hard part, and the currency should answer it.** Choose the target that takes the most seasons off T, not the cheapest one. Failure modes Chris named: (1) a big garrison makes its neighbours look cheap, when moving to another fief and attacking from there is often better; (2) at lower skill levels many quick weak conquests beat saving for one key fief: **quantity over quality** must be measurable in the same unit.
- **Cornering the lord multiplies a target's worth.** Killing the daimyo hands over his whole faction (a led loss gives the faction to the winner, `$DED4`). But a lord flees when out-strengthened if he owns a fief beside the battle (`combat_flee_to_fief_command` $AAA7; the AI in `ai_claim_province_when_strong_enough`), and the winner keeps only the spoils. The kill test (#91) saw the lord flee in 20 of 21. So a capital is worth its face value plus the faction **when he has nowhere to run**, or can be cornered in a few attacks: a graph property (his owned fiefs adjacent to the capital) the evaluation can read. Whether the current attack pricing counts it is unconfirmed; "faction collapse" was listed next in the frontier's 2026-11-12 plan and priced only in the calculated battle.
- **Method (Chris):** for predictable mechanisms like these, calculation beats racing.

## Escaping the local minimum (2026-12-16)
#159's situational hold did what it was built to do (wastes 3.77 → 3.17 a game; one-fief retakes 19% → 11.5%) and won 921 to 921. Every pricing error pointed toward the veto: the wait was priced at most 3 seasons and came at 5.3, because the projection hires every turn and play booms; P(waste) was priced 0.485 and came at 0.21, because a veto fires where the estimate is highest and so selects the overestimates (the optimizer's curse); a waste's delay was priced 16 seasons and measured about 9, because #158 compared positions that differ anyway. The estimates assumed a player that does not exist. Chris: *a lot of this was made on certain assumptions, and this is keeping us stuck in a local minimum.*

**Keep what was learned by sorting it by layer**, as an engine separates rules, evaluation and search:
| Layer | NA1 | Fate in a fresh engine |
|---|---|---|
| Rules (move generator) | ROM-verified formulas and the AI's own logic: combat, flee, recruit schedule, harvest | Kept whole: the game itself |
| Evaluation data | measured rates: odds, retakes, delays, the harvest-share table | Kept, tagged with the player that produced it; re-measured as play changes |
| Policy | promoted rules and presets | Demoted to candidate moves and move ordering; their measured effects become regression tests |

The policy layer is where the minimum lives. Each rule was tuned against the rules already in place, so they are co-adapted: change one and the others absorb it, which reads as "neutral" without meaning "no effect". Search replaces the policy layer; it does not add another rule to it.

**Start narrow and grow outward** (replace the player one decision at a time): let the engine own one decision in the slice where the measurement is cleanest and the stakes largest, the step from one fief to two (+2.54 win points a year, readable at z +24), with the current player playing everything else, and score it by ΔT at that stage. Widen its scope a stage at a time. Every price the engine uses is calibrated **on the decisions it actually takes**, as #159's `spell158.py` did, since a search maximizing over noisy prices selects their errors.

## Open Questions
- Is time (T against D) the right currency, and should the score be P(T < D), E[T], or both? How is T estimated before it is measured, from harvest share and fiefs held (#156's table read as time)?
- Does a single evaluation in this currency reproduce #158's 16 / 8 / 4 / under-a-year delays and #142's +2.54 points a year, with no phase terms?
- Why does conversion take 10 years? Serial conquest (one front at a time), the hold line's men, or the send logistics? If serial, is the endgame a scheduling problem with an exact answer?
- Is the horizon effect behind the attacks that do not stick (#158), and does a retake-window extension price them better than the measured delay?
- How do quantity (many quick weak conquests) and quality (one key fief) trade in seasons, and does the answer change with skill level?
- What is a cornered lord's faction worth as a target premium, and does the attack pricing count it today?
- At what empire size does bullying (sustained full-strength attacks) beat concentration, given the AI's recruit schedule and the chance a third party collects?

## Tags
[games](../../tags/games.md), [strategy](../../tags/strategy.md), [game-theory](../../tags/game-theory.md), [koei](../../tags/koei.md), [nobunagas-ambition](../../tags/nobunagas-ambition.md)
