---
status: active — thesis
created: 2026-12-16
published: true
layout: layouts/page.njk
title: "Rules Are Cached Search — Where the Rules Run Out"
---
# Rules Are Cached Search — Where the Rules Run Out
> In every game Chris has played seriously, rules give large gains and then stop. They are not positionally aware, and an engine fills the gaps. The reason is the same in Minesweeper, Sudoku, Nobunaga's Ambition and morality: **a rule is a search done once and stored, over a bounded window**, and some positions depend on constraints outside every window. What remains needs search, and where nothing is forced, the best guess. If P ≠ NP, that remainder can be shrunk but never closed.

**Links:** [NA1 project — why, findings, lessons](../projects/game-annotation/nes/na1/README.md) · [Computation and Information Theory](./computation-and-information.md#p-vs-np--the-minesweeper-argument-and-non-locality-of-constraints) (the Minesweeper non-locality argument; this page develops its "additional intuitions") · [Conservation of Complexity](../notes/conservation-of-complexity.md) (precompute or search: the same trade) · [Deontology vs. Consequentialism](./philosophy/morality/deontology-consequentialism.md#deontology-as-cached-consequentialism) (morality's version: rules as cached consequences) · [The Phase-Agnostic Engine](./gaming/phase-agnostic-evaluation.md) (the NA1 work this came out of) · [Board-Game Simulation Channels](./gaming/sim-channels/README.md#thesis--chess-not-chutes-and-ladders) (chess, not chutes and ladders) · [Act, Commit, Price, Constrain](./philosophy/dynamics/act-commit-price-constrain.md) · [The Margin Sets the Intelligence](./gaming/margin-sets-player-intelligence.md) · [Scope Confusion](./philosophy/morality/scope-confusion.md)
**Grounding:** Chris's synthesis (2026-12-16), assembled from vault pages and the [`na1-decompiler`](https://github.com/chrisaacson69/na1-decompiler) measurements cited as #N. Generalized Sudoku: Yato & Seta (2003). The P vs NP link is an argument, not a proof (see the caveat below).

## A rule is a stored search
"Strike when you hold the line", "a 1-2-1 against a wall", "a naked pair clears its row", "don't steal": each is the answer to many positions, worked out once and compressed into something applied without thinking. That is the precompute side of [conservation of complexity](../notes/conservation-of-complexity.md), and morality's version is already on the vault's books: [deontology is cached consequentialism](./philosophy/morality/deontology-consequentialism.md#deontology-as-cached-consequentialism). A rules engine is a partial lookup table: cheap where it applies, silent where it does not.

## Where the rules run out: the window
Every rule reads a bounded window of the position. The [Minesweeper argument](./computation-and-information.md#p-vs-np--the-minesweeper-argument-and-non-locality-of-constraints) is why windows fail: a constraint across the board can decide this cell, and widening the window only moves the edge (formally, bounded-width resolution is insufficient, Ben-Sasson & Wigderson 1999). Sudoku shows it as a ladder of techniques, each a wider window: singles, pairs, X-wings, swordfish. The rung above the last named pattern is the whole grid, which is search. On larger grids no fixed ladder keeps up: completing a generalized n²×n² Sudoku is NP-complete, and so is deciding whether a puzzle has a second solution (Yato & Seta 2003, by a solution-preserving reduction from partial Latin squares).

## What search adds: the forced move, and the best guess
An endgame tablebase is the limit case: search done in advance, so it is exact. Among engines, the ones that search deeper, and deeper selectively, tend to be stronger: the evaluation is the rule, and search works in the concrete. Where chance enters, search needs a rule for Nature's moves; [expectimax with a win/lose payoff](./gaming/phase-agnostic-evaluation.md#search-the-concrete-and-chance-2026-12-16) behaves like minimax around absorbing ruin and seeks variance when there is little left to lose.
Search finds the moves the rules miss. Where nothing is forced, it also ranks what is left by probability, which no rule does. The vault has both measured:
- **Minesweeper** ([Perfect Play](./gaming/sim-channels/ticket-to-ride.md#minesweeper-perfect-play-only)): the best player following the video's own advice wins 41%; the perfect-odds machine 51%, and **6 of those 10 points come from guessing better**. The rules were not wrong; they ran out.
- **Solved games** ([Board Odds](./gaming/sim-channels/solved-games.md)): in Checkers the best classic tip scores 53.5% against a normal player and six-move search 97.5%; in Connect 4 a one-line principle scores 80%, four-move look-ahead 95%, and the solver never loses.

## NA1: the measured shape of a rule set's limits
- **Rules get most positions right.** The base player strikes right at about 90% of one-fief sites; a one-year read found the 4 of 41 where waiting won (#160).
- **Rules tuned against rules co-adapt.** Each NA1 rule was tuned with the others in place, so changing one is absorbed by the rest and reads as "neutral". That is a local minimum, not proof of no effect: #159's hold kept more conquests and won 921 to 921.
- **A rule carries the conditions it was derived under.** A time evaluation fit on one player's games predicted the wrong sign on another's (+0.33 years came against −0.06 to −0.12 predicted), because "gold in hand means a conquest soon" held only for the player it was learned from.
- **Rare edges are invisible to a whole-game test.** A rule that fires rarely cannot move the win rate however right it is; it has to be measured where it fires.

## Morality: the framework is the rules engine; life is the position
The vault's morality framework is a rules engine, and the [cached-consequentialism page](./philosophy/morality/deontology-consequentialism.md) already says when it is re-derived: when the cache goes stale. The engine picture adds three things:
- **Rules order the options; they do not decide.** The framework says what to consider first, and the concrete case can overturn it, as search overturns move ordering.
- **A cache entry's validity domain is the conditions it was derived under**, the moral form of the off-policy evaluation above, and of [scope confusion](./philosophy/morality/scope-confusion.md).
- **Weights taper with position.** A duty's form does not change, but its weight depends on the situation: one evaluation read off a different position, not relativism.
"One still must live the concrete" (Chris) is the search step. The rules carry most of the load, and the remainder has to be worked out one position at a time.

**When chance is large, rules capture most of it** (NA1, #160's search-against-rule test). On binary choices (strike or wait, take or decline), a full-depth oracle added nothing over a rule tapered by stage, because the value gaps between choices were small next to the dice that follow. A cheap one-to-two-year read was worse than the rule, ruinous where the cost lay past its horizon. So the remainder that needs search is not fixed by the game's complexity alone: it shrinks as noise swamps the differences between moves, and grows with the number of distinct moves. Minesweeper's remainder is large because one move's outcome is certain death or not. NA1's binary choices are small, and its open question is whether richer choices (which target, how many men, which fronts) leave more.

## The residual and P vs NP
If P ≠ NP, no polynomial-size set of rules decides every instance of an NP-complete problem, so for those problems the remainder needing search never closes. Better rules shrink it and, as Chris observed in every NP-complete problem he worked, each wider rule finds new exceptions at its own edge. The vault's [caveat](./computation-and-information.md#p-vs-np--the-minesweeper-argument-and-non-locality-of-constraints) applies: this is an argument about window-based rules, and P vs NP asks about every algorithm, including ones that do not work by windows; an argument of this kind is "natural" in Razborov and Rudich's sense and probably cannot prove the separation. What it does say is practical: **plan for the remainder.**

## The working loop
Rules first, because they are cheap. Search the positions the rules leave. Measure where the rules fail, and distill what search finds back into rules, then re-test those rules where they will be used. It is the same loop as the morality page's test → cache → follow → re-test, and as an engine's self-play: the rule set improves, and the search stays on for what it cannot cover.

## Open Questions
- **Can the remainder be predicted from the constraints?** If the positions where rules fail are those with non-local constraints, they should be findable before measuring. NA1 is a testbed: do the sites where the base player errs concentrate where constraints reach past one fief (several fronts, turn order, third parties collecting the losses)? If so, the same test could locate the remainder in other domains. **First evidence (n = 4, anecdote; ledger #160's site tags):** the sites where waiting beat striking did not have more fronts or a more crowded board (3.25 against 4.03 fronts). The three large ones each had exactly one third clan beside the prize at 0.71-1.08 of the men we sent. That is non-local, but concentrated, and readable from the board before measuring. **It did not replicate** on the next 12 sites (third clan ≥ 0.7 of the men sent: −3.8 seasons; under 0.7: +5.9; noise at this n), so the claim is withdrawn pending a larger site set. One feature did separate outcomes in that run: the prize's state after the win (#160). Whether the *forecast* of that state predicts in advance is the open test.
- Does distilling search back into rules converge, or does each wider rule expose a new remainder at its edge, as in the Minesweeper windows?
- Which moral dilemmas are "non-local": decided by consequences outside any rule's window? Is that what makes a case hard rather than merely rare?

## Tags
[game-ai](../tags/game-ai.md), [chess-engine](../tags/chess-engine.md), [game-theory](../tags/game-theory.md), [mathematics](../tags/mathematics.md), [morality](../tags/morality.md), [philosophy](../tags/philosophy.md), [nobunagas-ambition](../tags/nobunagas-ambition.md)
