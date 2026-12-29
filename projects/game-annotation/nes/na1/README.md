---
published: true
layout: layouts/page.njk
title: "NA1 — Nobunaga's Ambition (NES)"
permalink: /projects/game-annotation/nobunaga/
---
# NA1 — Nobunaga's Ambition (NES)

> A 1980s strategy game taken apart down to its formulas, with an AI doing most of the reading. The cartridge can settle any claim about its code, which made this the best place to learn how to get trustworthy work out of an AI.

**Repo:** [`na1-decompiler`](https://github.com/chrisaacson69/na1-decompiler) *(public)* · [analysis site](https://chrisaacson69.github.io/na1-decompiler/) · **Sibling path:** `../na1-decompiler` · **Start at:** its `CONTEXT.md`, then `ROADMAP.md`
**Depends on:** `koei-nes` (family engine) → `emu-harness` (emulator, decompiler engine, gates)

**Links:** [Democracy 3 project — why, findings, lessons](../../../democracy3-solver/README.md) · [What Keeps Coming Up — lessons across projects](../../../../method/lessons-across-projects.md) · [NA1 — A Game-Design Crucible](../../../../research/gaming/nobunaga-crucible.md) (the game-design ideas it sparked) · [NES](../README.md) · [KOEI tools](../../koei/README.md) · [Game Annotation](../../README.md) · [Lowering Atlas](./lowering-atlas/README.md) · [project SDK](../../../CLAUDE.md)

## Why it exists
The [series](../../README.md) began as a stress test: can an AI explain old game code as a system, not just line by line? Tracing this game by hand had failed years earlier. The reason turned out to be hidden: most of the game is not the console's own machine code but a private bytecode, run by a small interpreter on the cartridge. Nobody could read it without first building something to translate it.

## What it found
- **The whole game, in readable C.** All 499 routines are translated. 494 are proven to have the same control flow as the original, and the other 5 are math helpers checked against the cartridge.
- **The opponent was simple all along.** It looks for the weakest neighbour it can reach and attacks if the odds clear a line. [The depth was in not knowing that.](../../../../research/gaming/hollow-opponent-perceived-depth.md)
- **A second, independent reading agreed.** The SNES version was decoded without looking at the NES results, then compared: [the formulas matched](../../../../research/gaming/na1-nes-snes-blind-regrade.md).
- **A computer player that runs on the real rules.** Early on it won 93 of 240 test games, later 180, [mostly by fixing leaks rather than adding intelligence](../../../../research/gaming/margin-sets-player-intelligence.md).

Open: pricing every move by how much it helps *win*, not by what it earns. Fitted win estimates have predicted games well and still chosen moves no better.

## What it taught about working with AI

**Getting the AI to read correctly**

| Lesson | What happened here |
|---|---|
| **Translate into a language the AI knows.** [Transpilation as Grounding](../../../../research/transpilation-as-grounding.md) | It was unreliable in a bytecode almost nobody has documented. An exact translator to C did the hard part, and the AI read the C. |
| **Wrong but tidy is worse than ugly.** [Repairing LLM Code](../../../../research/repairing-llm-code.md) | Two blind readers of a badly structured routine gave the same wrong answers. They read the page faithfully; the page was wrong. |
| **Reuse beats rebuild.** [Three-Layer Method](../../../../research/karpathy-three-layer-method.md) | The AI spent half an hour writing a new simulator while the decompiled source sat in the repo, ready to convert. |

**Proving the work**

| Lesson | What happened here |
|---|---|
| **Make a check decide, not an opinion.** [The Anchor Method](../../../../method/anchor-method.md) | A structured routine is kept only if it matches the bytecode; otherwise it stays in its plain form. |
| **A check covers only what it tests.** [Lessons by phase](../../../../method/re-controller-lessons.md) | 323 comparisons were translated backwards and passed every structural check. Running the original code exposed them. |
| **Verify against something lower, not a second opinion.** [same page](../../../../method/re-controller-lessons.md) | A checker working from the bytecode corrected 29 of 50 names that had been proposed from the C. |
| **When every fix hits the same wall, question the wall.** [The Anchor Method](../../../../method/anchor-method.md) | Fix after fix changed the translator. The real obstacle was how the check defined "the same". |

**Judging when there is no answer key**

| Lesson | What happened here |
|---|---|
| **Doubt a welcome number.** [When There Is No Oracle](../../../../method/lest-testing-vs-re-rules.md) | The same player won 172 to 192 of 240 games on different dice, so several "gains" had been luck. |
| **Work out what you can before testing it.** [Derive or Measure](../../../../research/philosophy/epistemology/derive-or-measure.md) | "No effect" often meant the test was too small to see one that the formulas already gave. |
| **Look at single cases, not just averages.** [The Margin Sets the Intelligence](../../../../research/gaming/margin-sets-player-intelligence.md) | Chris read individual games and found armies marching without rice. That one fix took wins from 93 to 135. |
| **Rules run out.** [Rules Are Cached Search](../../../../research/rules-and-search.md) | Rules tuned beside each other absorb each other's changes, so a real improvement can read as neutral. |

More than a hundred smaller rules, sorted by phase, are in the [build-tool lessons](../../../../method/re-controller-lessons.md).

## Where it reaches
- **Beyond games:** the same approach could apply to old business code such as COBOL: [translate exactly, then let the AI reason](../../../../research/transpilation-as-grounding.md#the-application-cobol-and-legacy-modernization). That is an argument so far, not something tried here.
- **Planning and economics:** [Act, Commit, Price, Constrain](../../../../research/philosophy/dynamics/act-commit-price-constrain.md) · [NA1 Turn Economy](../../../../research/gaming/na1-turn-economy.md) · [One Evaluation Across Every Time Scale](../../../../research/gaming/phase-agnostic-evaluation.md)
- **Game design:** [Randomness as Termination](../../../../research/gaming/n3-termination-and-randomization.md) · [The Dead-Verb Test](../../../../research/gaming/dead-verbs-mechanism-viability.md) · [KOEI AI across five games](../../../../research/gaming/koei-ai-combat-evolution.md)
- **Same lessons, another game:** [risk-table-lab](../../../risk-table-lab/README.md), where a small solved version stands in for the cartridge

## Tags
[nes](../../../../tags/nes.md) · [6502](../../../../tags/6502.md) · [mmc1](../../../../tags/mmc1.md) · [nobunagas-ambition](../../../../tags/nobunagas-ambition.md) · [reverse-engineering](../../../../tags/reverse-engineering.md) · [assembly](../../../../tags/assembly.md) · [methodology](../../../../tags/methodology.md) · [grounding](../../../../tags/grounding.md)
