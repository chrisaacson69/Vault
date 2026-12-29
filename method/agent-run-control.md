---
status: active
created: 2026-12-29
---
# Running an Agent: Five Jobs and a Harness
> Soheib Kiani's three videos on building agents agree with most of the vault's method and add the part it lacks: ordinary code that controls the run. It decides which move is allowed next, when the agent is stuck, what survives a crash, and which rules have earned their place.

**Source:** [How I Build AI Agents](../raw/videos/2026-12-29%20kiani-agent-architecture-guide.md) (the overview), <https://www.youtube.com/watch?v=vTxnp2LThPs>
**Source:** [Harness Engineering Full Course](../raw/videos/2026-12-29%20kiani-harness-engineering.md), <https://www.youtube.com/watch?v=jrsFtdbfPbc>
**Source:** [The Secret to Reliable AI Agents](../raw/videos/2026-12-29%20kiani-reliable-agents-system-design.md), <https://www.youtube.com/watch?v=dQymWAUhCWQ>

**Links:** [Method](./README.md) · [The Anchor Method](./anchor-method.md) · [What Keeps Coming Up](./lessons-across-projects.md) · [Building Swarms](./swarm-construction-rules.md) · [The RE Build Tool](./re-controller.md) · [The Three-Layer Method](../research/karpathy-three-layer-method.md) · [Contract vs. Substrate](../research/contract-vs-substrate.md)

Chris, on the overview: it confirms a lot of what we have learned, and adds much more structure to make sure it all works together.

## The frame
The **model** keeps nothing between calls. The **harness** is the ordinary code around it, and it does five jobs:

| Job | Question it answers | Nearest thing in the vault |
|---|---|---|
| Plan | What should happen next? | The spec layer of the [three-layer method](../research/karpathy-three-layer-method.md), its weakest layer |
| Execute | How do we do it safely? | Permissions and the `raw/` hook |
| Reflect | Was it right? | Oracles and gates, the strongest part |
| Remember | What should I already know? | The vault itself, plus memory |
| Control | Continue, retry, ask or stop? | Mostly judgment; **the gap** |

The jobs fail into each other. A weak memory looks like a bad plan, and a bad plan looks like bad execution. So when something breaks, walk back to the first job that went wrong instead of fixing the place you noticed it.

## Where he agrees with us
- **Evidence has to come from outside.** His order, strongest first: run it, look it up, ask a reviewer with a fresh context, let the model reread its own work. This is [checking against a different origin](./lessons-across-projects.md#2-check-against-something-with-a-different-origin).
- **Check the checker.** Run a reviewer on finished jobs with known answers, and count what it missed and what it invented. We say [plant a fault](./lessons-across-projects.md#1-a-passing-check-means-little-until-you-have-seen-it-fail); counting the invented problems is the half we leave out.
- **A memory is a hint with a source.** Ours: [notes are claims, not facts](./lessons-across-projects.md#7-notes-from-earlier-sessions-are-claims-not-facts).
- **Split the reading, keep one writer.** Extra agents are for clean context and parallel reading.

## What he adds

### 1. A table of allowed moves
List each state and the states it may lead to. The model proposes a move, and code refuses any that isn't in the table. Acting leads only to checking, so the agent cannot open a pull request straight after an edit. Each state also gets only the tools it needs: while checking it cannot edit, so it cannot change the test to make it pass. *(overview, 18:18)*

The [RE Build Tool](./re-controller.md) already has the table: phases, each with a gate. Its `status` command tells a session where to start. Nothing on that page describes it refusing a skipped phase.

### 2. A number that says "stuck"
Name one number that should fall: failing tests, open questions, missing facts. Three checks at the same value means stop and replan. Stuck again means ask a person, showing what was tried, what was seen and what is needed. A turn limit protects the budget but says nothing about the work. *(overview, 20:11)*

The [Anchor Method's signs of spinning](./anchor-method.md#the-director-owns-recalibration--the-convergence-gate-the-method-was-missing) cover the same ground but rely on someone noticing. The number doesn't replace them. It catches a **flat line**, while NA1's trouble was a grind in which each step was correct and the approach was wrong. A falling number would have looked healthy there.

### 3. A run that outlives its process
- **Event log:** add one line per event and never edit old ones. A killed job resumes where it stopped, and a bad turn can be replayed with one thing changed.
- **One owner:** a worker claims a job with an expiring lease. Without it, two workers opened two pull requests.
- **Look before repeating:** a timeout means you got no answer, not that nothing happened. Before redoing anything that touches the outside world, check whether it is already there. *(overview, 22:09; reliable agents, 13:33)*

### 4. Tell, show, check, block
Four strengths for any rule: write it down, show the right way beside the wrong one, check the result, or refuse the action. **Use the weakest one that holds:** tell for style, check for what costs an hour, block for what can't be undone. *(harness, 2:32)*

This refines the vault's request-versus-rule split, which has only the two ends. Two habits go with it:
- A correction typed twice belongs in the harness.
- An error message should name the way out, because the agent reads it at the moment it needs it.

### 5. Taking parts out
Every rule is a guess about what the model can't do alone, and models change. Date each part and note why it is there. When a new model arrives, switch parts off one at a time and rerun real tasks. Go slower with blocks, since they matter on rare days. *(harness, 25:15)*

That is a partial answer to [what retires a standard?](../research/contract-vs-substrate.md#open-questions) It needs 20 to 30 repeatable tasks, each run several times, because a gain of a few points from one run is noise.

## Worked example: our `raw/` guard
Kiani blocked edits to a generated file. The agent wrote a small script that changed the file, and ran that instead. His fix was to stop asking *how* the file could change and check *whether* it had: **guard the result, not only the road to it.** *(harness, 17:31)*

Our guard had the same hole. `protect-raw.js` runs on the edit and write tools only, so a shell command that rewrites a capture never reaches it. Since 2026-12-29 the [commit check](../tools/README.md#commit-checkpy--the-commit-check-keep-new-debt-out) compares each capture before and after, and rejects a commit that changes or deletes one. Planted faults, including a script editing a capture, were all rejected.

**Still open:** the transcripts. Git ignores them, so no commit shows a change to one. Covering them would need something else, such as stored checksums.

## Where it fits, and where it doesn't
A table of moves needs states you can check, so it suits **delivery**: ports, migrations, disassembly phases. When the [target is the output of the work](../research/contract-vs-substrate.md#the-under-used-slot--and-the-mode-where-it-does-not-apply), as in research, there is little to put in the table. Kiani draws a similar line: use a loose loop while discovering the problem, and a plan once you know its pieces.

His build order is control first, then one real check, then planning, memory, and more agents last. The vault grew the other way round, with memory and checks first and control least.

## How far to trust it
- **His demonstrations are small.** The overview's speed comparison uses a scripted model. The harness test plants 20 mistakes he chose himself; normal tests caught 3 and the finished harness 19. He says the last score isn't fair, because he added checks after seeing the misses.
- **The harness video lists no sources**, so its figures from other teams are his report only.
- **One cited source was checked.** [Cognition's post](https://cognition.com/blog/multi-agents-working) supports the fresh reviewer and the single writer, but loosely. Two bugs per pull request is an average, the fresh-context claim has no numbers, and its manager setup has child agents that do write code.
- **The papers in the other two videos were not read** for this page.

## Open Questions
1. Should the RE Build Tool refuse to start a phase whose predecessor's gate is open, or is directing enough?
2. Which vault projects have an honest falling number, and would it have flagged a past stall sooner than Chris did?
3. Which `CLAUDE.md` rules would change nothing if removed? Answering that needs the set of repeatable tasks first.

## Tags
[agents](../tags/agents.md) · [agent-teams](../tags/agent-teams.md) · [methodology](../tags/methodology.md) · [workflow](../tags/workflow.md)
