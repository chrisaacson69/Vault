---
status: active
created: 2026-12-29
---
# How the Vault Works
> An AI can produce work faster than anyone can check it. The vault is how Chris gets good work out of one anyway: keep what was learned, turn it into rules, and check the results against something that can prove them wrong.

**Links:** [What Keeps Coming Up](./lessons-across-projects.md) · [Process Map](./process-map.md) · [Method](./README.md) · [The Cyborg Model](../research/cyborg-model.md) · [The Four Trunks](../research/philosophy/the-four-trunks.md) · [Index](../INDEX.md)

## What it is
The vault started in February 2026 with nine projects. It now holds about thirty, with the research behind them and the rules that came out of both. An AI starts most sessions knowing nothing of the last one. Here it starts with an index, linked pages and a rules file, so each session builds on the ones before.

The work is shared, and "we" on these pages means both. Chris brings the questions, the knowledge of the subject and the judgment about what is good enough. The AI brings speed and reach. Neither would have got here alone, which is the argument of [The Cyborg Model](../research/cyborg-model.md). The skill on show is running that partnership: choosing the right problem, setting it up so a wrong answer gets caught, and knowing when to change course.

## How it grew
The structure grew out of running projects and thinking through videos and papers. Several times, other people later reached the same place, which is a good sign the idea holds. The dates are in the [public history](https://github.com/chrisaacson69/Vault/commits/master).

| What we had | Where others arrived too |
|---|---|
| **February:** a master index, linked pages, tags and a rules file for the AI, all in the first commit | **April:** Andrej Karpathy published his "LLM Wiki", with [the same basic structure](../notes/karpathy-llm-wiki-convergence.md). The vault then took its `raw/` folder from him. |
| **February:** a note that limits on an AI belong in code: ["the system won't let you" vs "please don't"](../research/llm-grounding-problem.md#the-translation-challenge) | **June:** a video on Karpathy's method drew [the same line](../research/karpathy-three-layer-method.md), between requests and rules, and showed we hadn't applied it to our own files. We then added a guard. |
| **June:** check AI-written code [against a lower artifact](../research/repairing-llm-code.md), not against another opinion | **August:** an auditor of AI-built apps called for [verification outside the system that did the work](../research/contract-vs-substrate.md). **October:** a video gave the same reason [AI decompiling works](../research/ai-decomp-wave.md). |

Good outside ideas were adopted too, and the pages say where they came from.

## What the projects taught
Most of the projects are games, because a game often has a right answer to check against. The [lessons page](./lessons-across-projects.md) has eight lessons with their cases. Three show the range:

- **A passing check can be wrong.** [Nobunaga's Ambition](../projects/game-annotation/nes/na1/README.md) is a 1980s Nintendo game turned back into [readable code](https://github.com/chrisaacson69/na1-decompiler). During that work, [323 comparisons came out backwards](./lessons-across-projects.md#1-a-passing-check-means-little-until-you-have-seen-it-fail) and passed every structural check. Running the original code exposed them.
- **A good score can hide a bad answer.** [Democracy 3 Solver](../projects/democracy3-solver/README.md) finds policies for a chosen goal in a political strategy game ([code](https://github.com/chrisaacson69/democracy3-solver)). Its best plan showed [zero crime](./lessons-across-projects.md#5-what-the-measure-cant-see-it-treats-as-free). Chris thought it "just seemed odd", and was right: organized crime was still running where the score couldn't see it.
- **Knowing the subject beats more tuning.** Chris read through single games and saw an AI player marching [armies without rice](./lessons-across-projects.md#6-look-at-real-cases-with-someone-who-knows-the-subject). Fixing that took its wins from 93 to 135 of 240.

## How an idea becomes a rule
An idea is tried in a project. If it keeps proving true, it is written up as a lesson. If it should always apply, it goes into [the files the AI is told to follow](../CLAUDE.md), and where code can enforce it, code does.

Then the rule itself gets tested. In June we added a guard to stop the AI editing saved sources. In December Chris pointed out how hard it was to be sure we were following our own process, so every rule was checked for what actually enforces it. The guard turned out to be skipped in sessions started from another folder, which had become the usual way to start one. It was fixed on the computer in use, tested by trying to break it, and [backed by a second check](../tools/README.md#commit-checkpy--the-commit-check-keep-new-debt-out). The [process map](./process-map.md) lists all 45 rules and what enforces each, including those that still rely on the AI's cooperation.

**The point:** a rule isn't enforced because a page says so. Break it on purpose and see what happens.

## Why the philosophy is here
The philosophy and debate pages ask how anyone tells a true claim from a persuasive one. That is also the daily problem of working with an AI.

- **Agreement is only evidence when the parties [had no other reason to agree](../research/philosophy/the-four-trunks.md#trunk-2--verification-epistemology).** A second AI reading the same text may repeat the first one's mistake, so work is [checked against something with a different origin](./lessons-across-projects.md#2-check-against-something-with-a-different-origin).
- **[Accurate numbers can support a false conclusion](../research/philosophy/epistemology/reading-outcome-statistics.md).** In a test of the board game Risk, "an aggressor won 52% of games" sounded even, but [five aggressors shared it](../projects/risk-table-lab/README.md#what-it-taught-about-working-with-ai), about 10% each, against 48% for the one careful player.

## Limits
This is one person's system, and nobody has run the same projects without it for comparison. It shows how the work is done, not how much time or how many mistakes it saves.

**Fresh-reader check, 2027-01-01:** a fresh agent checked this version against its sources and the git history. It raised eight points, and the wording was corrected for each. The main one: an earlier draft made the order of ideas tidier than it was.

## Tags
[methodology](../tags/methodology.md) · [ai](../tags/ai.md) · [workflow](../tags/workflow.md) · [epistemology](../tags/epistemology.md)
