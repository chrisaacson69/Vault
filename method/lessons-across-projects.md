---
status: active
created: 2026-12-28
---
# What Keeps Coming Up — Lessons on Working With AI Across Projects
> The projects here have little in common: a cartridge decompiler, a Risk player, a policy optimizer, a DJ tool. The same eight lessons turned up in more than one of them. Each is listed with the cases that taught it.

**Links:** [Method](./README.md) · [NA1](../projects/game-annotation/nes/na1/README.md) · [Risk Table Lab](../projects/risk-table-lab/README.md) · [Democracy 3 Solver](../projects/democracy3-solver/README.md) · [HeroClix](../projects/heroclix/README.md) · [Two Libraries Out of a Grown Tool](../research/dj-library-extraction.md) (the DJ work) · [MOO1 reverse engineering](../projects/moo1-re/README.md) · [The Cyborg Model](../research/cyborg-model.md)

**The short version:** an AI produces work faster than anyone can read it, so most of the engineering is in how you find out whether it is right.

## Can you trust the check?

### 1. A passing check means little until you have seen it fail
- **NA1:** 323 comparisons were translated backwards and passed every structural check, because none of them tested direction. [Running the original code exposed them](./re-controller-lessons.md).
- **DJ tools:** passing tests misled in five different ways, including a data move that left them with [no cases to run](../research/dj-library-extraction.md).
- **Mappy:** nobody had measured one of the checks. Measuring it showed the tools were [inventing routines that don't exist](./re-controller.md), and one had already been given a name.

**Do:** plant a fault and watch the check catch it. Treat zero cases as a failure.

### 2. Check against something with a different origin
- **NA1:** a checker reading the bytecode corrected [29 of 50 names](./re-controller-lessons.md) that had been proposed from the translated C.
- **DJ tools:** the "Rekordbox references" used to judge the analysis turned out to be [the tool's own export](../research/dj-library-extraction.md).
- **MOO1:** the game file, a fan rebuild, the official guide and a third-party teardown are [ranked by where each came from](./data-first-re.md). Reading the original code exposed a bug in the rebuild.

**Do:** before trusting an agreement, ask whether both sides share a source.

### 3. Convert what exists before building new
- **NA1:** the AI spent half an hour on a new simulator while [the decompiled source sat ready to convert](../research/karpathy-three-layer-method.md).
- **DJ tools:** each module was moved, not rewritten, and had to [match the original's output exactly](../research/dj-library-extraction.md).
- **Brood War matrix:** the combat rules were [converted from an open engine's source](../projects/bw-combat-matrix/README.md) instead of wiki tables.

**Do:** look for the source first. A conversion can be checked against it; a rebuild starts with nothing to check against.

## Can you trust the number?

### 4. Treat a surprisingly good result as a bug report
- **Democracy 3:** two of the best ways to buy jobs appeared to cost nothing. A sign error had hidden their real prices, and they were [among the worst](https://github.com/chrisaacson69/democracy3-solver/blob/main/notes/findings.md).
- **NA1:** the same player won 172 to 192 of 240 games on different dice, so [several "gains" had been luck](./lest-testing-vs-re-rules.md).
- **Risk:** "an aggressor won 52% of games" sounded like an even fight, but [five aggressors were sharing it](../projects/risk-table-lab/README.md).

**Do:** ask what would make the number wrong, and look for that before reporting it.

### 5. What the measure can't see, it treats as free
- **Democracy 3:** the best plan showed zero crime while organized crime and a black market ran on. The crime score was already at its floor, so [ending them earned nothing](https://github.com/chrisaacson69/democracy3-solver/blob/main/notes/findings.md).
- **HeroClix:** a cheap brawler [ranked first](../research/gaming/dnd-monster-tournament-markov.md) because range and special powers weren't modelled. The same gap said the era's top damage dealer [could never beat Thanos](../projects/heroclix/README.md).
- **Monopoly:** automatic tuning got stuck because the model priced each trade alone. [No setting could fix that](../research/gaming/multiplayer-coalition-problem.md).

**Do:** list what the score leaves out. When tuning stalls, question the model, not the settings.

### 6. Look at real cases, with someone who knows the subject
- **NA1:** Chris read single games and saw armies marching without rice. [That fix took wins from 93 to 135 of 240](../research/gaming/margin-sets-player-intelligence.md).
- **Democracy 3:** the crime blind spot surfaced because Chris thought the result ["just seemed odd"](https://github.com/chrisaacson69/democracy3-solver/blob/main/notes/findings.md).
- **DJ tools:** where the measurements ran out, [listening decided](../research/dj-library-extraction.md).

**Do:** show an expert the actual output, not only the summary.

## Can you trust the record?

### 7. Notes from earlier sessions are claims, not facts
- **Democracy 3:** the design notes said one thing about the economy and every script did another, so [every result until then had used the wrong setting](../projects/democracy3-solver/README.md).
- **DJ tools:** "ffmpeg is blocked" was believed for two days. [Only a companion program was](../research/dj-library-extraction.md).
- **Mappy:** two of the three "false" routines on the to-fix list [were real](./re-controller.md).

**Do:** recheck a note against the code before building on it. An AI will repeat a wrong note as confidently as a right one.

### 8. Keep the correction beside the claim
- **Democracy 3:** a result reported as a free gain was measured again after a model fix and [had a small cost](https://github.com/chrisaacson69/democracy3-solver/blob/main/notes/findings.md). Both numbers are on the page.
- **Risk:** an early sign of players ganging up was [really a fight over the centre territory](../projects/risk-table-lab/README.md).
- **DJ tools:** several confident statements were withdrawn, each because [the next step rechecked the last](../research/dj-library-extraction.md).

**Do:** after a fix, measure again instead of quoting the old number.

## Who does what
The split was similar in most of these cases. Chris chose the question, knew the subject and noticed when an answer looked wrong. The AI built the tools and ran the tests quickly enough that a wrong idea was cheap to drop. [The Cyborg Model](../research/cyborg-model.md) makes the general case.

## Limits
These are one person's projects, mostly games, where a right answer often exists to check against. Nobody ran the same project without these habits for comparison. The lessons recur, but how much each one is worth has not been measured.

## Tags
[methodology](../tags/methodology.md) · [ai](../tags/ai.md) · [grounding](../tags/grounding.md) · [software-engineering](../tags/software-engineering.md)
