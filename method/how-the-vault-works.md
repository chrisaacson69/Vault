---
status: active
created: 2026-12-29
---
# How the Vault Works
> An AI can produce work faster than anyone can check it. The vault is Chris's working answer: write down what was learned, turn it into rules, and find out which rules actually hold.

**Links:** [What Keeps Coming Up](./lessons-across-projects.md) · [Process Map](./process-map.md) · [Method](./README.md) · [The Cyborg Model](../research/cyborg-model.md) · [The Four Trunks](../research/philosophy/the-four-trunks.md) · [Index](../INDEX.md)

## What it is
Chris's daily working notes since February 2026: projects, research, debates and philosophy, kept as linked text files and maintained with an AI. The AI starts most sessions knowing nothing of the last one, so whatever should carry over has to be written where the next session will find it.

## How something learned becomes something enforced
Work can enter at any stage. Many lessons came from projects, not from a saved source.

| Stage | What happens | Where |
|---|---|---|
| **Source** | A video, paper or debate is saved and not changed afterwards | `raw/` |
| **Page** | Its claims are worked through and linked to what is already there | [research](../research/README.md) |
| **Project** | Ideas are built or tested | [projects](../projects/README.md) |
| **Lesson** | What turns up in more than one project is written once, with its cases | [What Keeps Coming Up](./lessons-across-projects.md) |
| **Rule** | A lesson that should always apply goes into the files the AI is told to follow | [vault manual](../CLAUDE.md), [project rules](../projects/CLAUDE.md) |
| **Check** | Where code can test a rule, code does | [commit check](../tools/README.md#commit-checkpy--the-commit-check-keep-new-debt-out) |

Few things make the whole trip, and most shouldn't. A rule gets [the weakest enforcement that holds](./agent-run-control.md#4-tell-show-check-block): tell, show, check or block.

## One rule, start to finish
Saved sources must never be edited, because every page built on one depends on it.

1. **June 2026, a request becomes a rule.** A video on [Andrej Karpathy's method](../research/karpathy-three-layer-method.md) separated *requests*, which an AI can ignore, from *rules*, which code enforces. "Don't edit sources" was only a request, so Chris had a hook added: a small script that runs before the AI edits a file and can refuse.
2. **August, a warning.** A page on [what is safe to hand to a tool](../research/ai-as-cognitive-tool.md#worked-specimen--this-vault) argued that checking can be handed over too, and then nobody notices when it lapses. It named the new hook as "a new thing that can silently stop working." A month earlier, a different hook had been found running and doing nothing.
3. **December, the failure is found.** [Three videos on building agents](./agent-run-control.md) showed that a shell command could get round the hook, so a second check was added when changes are committed. Later that day, testing the hook itself showed [a bigger gap](./process-map.md#what-it-shows): it did nothing in sessions started outside the vault's folder. In one test it never ran, and in an October session it ran but couldn't find its script. All 40 sessions on record on this machine started outside.
4. **The repair.** The hook is now installed for every session on this machine, and it refused an edit made to test it. One gap remained: most transcripts aren't in git, so only the hook protected those. The commit check now [compares their fingerprints](../tools/README.md#commit-checkpy--the-commit-check-keep-new-debt-out) too.

**What it taught:** a rule isn't enforced because a page says so. Break it on purpose and see what happens.

## Why the philosophy is here
The philosophy and debate pages ask how anyone tells a true claim from a persuasive one. That is also the daily problem of working with an AI. Some of these links were made as the pages were written; this table collects them.

| The idea | The same idea at work |
|---|---|
| Agreement is evidence when the parties [had no other reason to agree](../research/philosophy/the-four-trunks.md#trunk-2--verification-epistemology) | [Check against something with a different origin](./lessons-across-projects.md#2-check-against-something-with-a-different-origin). A second AI reading the same text may repeat the first one's mistake. |
| Objective measurements [don't add up to an objective score](../research/philosophy/epistemology/weighting-problem.md), because someone chose what to count | [What the measure can't see, it treats as free](./lessons-across-projects.md#5-what-the-measure-cant-see-it-treats-as-free) |
| [Even accurate numbers can support a false conclusion](../research/philosophy/epistemology/reading-outcome-statistics.md) | [Check what a number measures](../projects/risk-table-lab/README.md#what-it-taught-about-working-with-ai). In a Risk test "an aggressor won 52% of games" sounded even, but five aggressors shared it. |
| A system of rules is only as strong as [its weakest point of enforcement](../research/philosophy/dynamics/the-godel-governance-problem.md#the-enforcement-bypass-problem) | Know [which rules are enforced](./process-map.md), and [guard the result, not only the road to it](./agent-run-control.md#worked-example-our-raw-guard) |

## What the projects taught
Most of the projects are games, because a game often has a right answer to check against. The [lessons page](./lessons-across-projects.md) has eight lessons with their cases. Three show the range:

- **A passing check can be wrong.** While translating a 1980s game back into readable code, [323 comparisons came out backwards](./lessons-across-projects.md#1-a-passing-check-means-little-until-you-have-seen-it-fail) and passed every structural check. Running the original code exposed them.
- **A good score can hide a bad answer.** An optimizer for the policy game Democracy 3 reported [zero crime](./lessons-across-projects.md#5-what-the-measure-cant-see-it-treats-as-free) while organized crime carried on, because the crime score was already at its floor. Chris thought it "just seemed odd."
- **Someone who knows the subject has to look.** Chris read single games and saw the AI player sending [armies out without rice](./lessons-across-projects.md#6-look-at-real-cases-with-someone-who-knows-the-subject). Fixing that took its wins from 93 to 135 of 240.

## What doesn't work yet
From the [process map](./process-map.md), as of 2026-12-29:

- **Most rules rely on the AI following them.** Of 45, 17 are only written down and 14 are shown by example. Ten are checked, but six of those only when someone starts the check. Four are blocked, each only in part.
- **Some rules may never be seen.** 11 of the 45 are read only if someone opens their page.
- **Knowing when to stop, retry or ask is the weakest area.** One case is now caught automatically: after two background runs with no new direction, another long one waits for [a fresh agent to read the record](./agent-run-control.md#worked-example-catching-a-wrong-approach). The rest is judgment.
- **Setup doesn't travel by itself.** Each computer needs [one command](../notes/memory-bootstrap.md#1b-user-level-hooks-and-the-kernel-pointer-added-2026-12-29) to install and test the hooks. Only one has been done.
- **Some protection is partial.** A change to a transcript kept out of git is noticed at the next commit, but there is no copy to restore. The check for an independent review confirms only that a note exists, not that the review was any good.
- **The index is too long.** It should be a quick map, but more than 200 of its roughly 480 entries exceed the 300-character limit. The limit applies to new and lengthened entries, so the old ones remain.

## Limits
This is one person's system, and nobody has run the same projects without it for comparison. It shows how the work is done and what went wrong. It doesn't show how much time or how many mistakes the system saves.

**Fresh-reader check, 2026-12-29:** a second agent checked the draft against its sources and raised thirteen points, all accepted. The main one: the hook story was tidier than what happened, with two steps in the wrong order.

## Tags
[methodology](../tags/methodology.md) · [ai](../tags/ai.md) · [workflow](../tags/workflow.md) · [epistemology](../tags/epistemology.md)
