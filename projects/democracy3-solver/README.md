---
status: active
created: 2026-08-10
---
# Democracy 3 Solver
> Turn a political strategy game into a model you can optimize: say what a good country looks like, and it finds the policies that get closest without running a deficit. The hard part turned out to be saying what "good" means.

**Logical name:** `democracy3-solver` · **Sibling path:** `../democracy3-solver` · **Remote:** [github.com/chrisaacson69/democracy3-solver](https://github.com/chrisaacson69/democracy3-solver) *(public)* · **Stack:** Python, plus a browser page for trying policies by hand
**Start at:** the repo's `README.md` (status), then `notes/findings.md` (every result) and `notes/scope.md` (the agreed question)

**Links:** [What Keeps Coming Up — lessons across projects](../../method/lessons-across-projects.md) · [Oracles Are Objective Functions](../../research/oracles-as-objective-functions.md) · [MOO1 Opening Optimizer](../moo1-opening-optimizer/README.md) (the sister project) · [NA1](../game-annotation/nes/na1/README.md) · [Risk Table Lab](../risk-table-lab/README.md) · [project SDK](../CLAUDE.md)

## Why it exists
Chris wanted to see whether a game could be "solved" from its own data files with linear programming. Democracy 3 suits that: its whole simulation is a set of spreadsheets linking about 120 policies to outcomes such as health, crime and jobs. Elections were left out on purpose. The interesting question ran backwards: given the country you want, which policies produce it? There is no single answer, because a no-tax state and a full welfare state are both valid goals.

## What it found
- **Spending better beats taxing more.** At today's tax rates, moving the money around cuts unemployment from 38% to 22%, more than doubles the health score and turns a deficit into a surplus.
- **Programs are not what their names say.** Military spending works mostly as a jobs program, and State Pensions as poverty relief. The same poverty relief is available for about $258 billion less.
- **Maximizing one number wrecks the rest.** Cutting both programs gives a $311 billion surplus, with 65% unemployment and about 20 times the crime.
- **Fixing crises first leaves fewer of them.** This is how Chris plays, and it held at all four optimizer settings tried. Whether it also gives better overall welfare depends on the settings (see the last table).

These describe the game's model, not real countries. The simulator has been checked against a saved game, but not yet against an independent record of the game's own calculations. Debt and interest are not modelled yet either.

## What it taught about working with AI

**Asking the right question**

| Lesson | What happened here |
|---|---|
| **Agree on the question before building.** | Chris asked the AI not to solve it in one go, but to ask when unsure. Settling the scope first removed voting, assassination plots and political capital. |
| **What the score can't see, it treats as free.** [Findings](https://github.com/chrisaacson69/democracy3-solver/blob/main/notes/findings.md#clamped-outcomes-are-blind-spots-and-the-optimiser-exploits-them) | The best plan showed zero crime while organized crime carried on. Crime was already at its floor, so fixing more of it earned nothing. |
| **A narrow goal does more damage as the search improves.** [Findings](https://github.com/chrisaacson69/democracy3-solver/blob/main/notes/findings.md#freeing-the-basin-helps-broad-objectives-and-hurts-narrow-ones) | Given more freedom, the "zero crime" plan kept crime at zero and let unemployment rise from 7% to 36%. |
| **Ask whether the model can express the idea at all.** [Findings](https://github.com/chrisaacson69/democracy3-solver/blob/main/notes/findings.md#does-the-model-give-private-provision-a-fair-hearing) | A state with no taxes collapsed. But the game has no private security or courts, so the test was stacked against the idea from the start. |

**Trusting the answer**

| Lesson | What happened here |
|---|---|
| **The higher score can be the worse answer.** [Notes](https://github.com/chrisaacson69/democracy3-solver/blob/main/notes/layer2.md#read-these-two-numbers-carefully) | One optimizer reached a perfect 3.0 by assuming crises never change. Without that assumption, the same plan scored 2.79 and ran a deficit. |
| **Something for nothing is a bug.** [Findings](https://github.com/chrisaacson69/democracy3-solver/blob/main/notes/findings.md#correction-to-the-marginal-rankings-above) | Two health policies looked like free jobs. A sign error had hidden their cost, and they were among the worst buys. |
| **Test what people will actually use.** [Findings](https://github.com/chrisaacson69/democracy3-solver/blob/main/notes/findings.md#and-a-defect-the-recipes-advertised-numbers-their-own-checklist-could-not-produce) | Rounding a 74-policy plan to two decimals, so it could be typed in, set off a crisis and lost a sixth of its score. |

**Keeping the record straight**

| Lesson | What happened here |
|---|---|
| **A written decision is not an implemented one.** [Scope](https://github.com/chrisaacson69/democracy3-solver/blob/main/notes/scope.md#open-mechanics-homework--empirical-not-scope-decisions) | The notes said to use an average world economy. Every script used the saved game's weaker one instead, and nothing failed. |
| **Rerun old numbers before repeating them.** [Findings](https://github.com/chrisaacson69/democracy3-solver/blob/main/notes/findings.md#crisis-first-leaves-fewer-crises-its-welfare-win-did-not-hold-up) | Checking this page on 2026-12-28 moved the pension saving from $293 to $258 billion. It also undid a headline: fixing crises first was recorded as better for welfare, but across four optimizer settings it won only twice. |
| **Test files can leak data.** | A saved game sat in the public repo as a test file, though the game's other data was kept out. It was removed from the whole history. |

Chris set the question, brought the experience of playing, and asked about results that looked odd. The AI built the simulator and optimizers and measured the answers. That is the split in [The Cyborg Model](../../research/cyborg-model.md).

## Where it reaches
- **Choosing what to measure:** [Oracles Are Objective Functions](../../research/oracles-as-objective-functions.md) · [Watching the Solver Learn](../../method/watching-the-solver-learn.md)
- **Clever move or loophole?** [Pluto on the Brood War Ladder](../../research/gaming/pluto-broodwar-apm-over-strategy.md) asks the same of a bot that wins on speed
- **Converting instead of rebuilding:** the simulator runs the game's own files, as in the [Three-Layer Method](../../research/karpathy-three-layer-method.md)

## Tags
[python](../../tags/python.md) · [games](../../tags/games.md) · [simulation](../../tags/simulation.md) · [methodology](../../tags/methodology.md)
