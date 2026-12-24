---
status: active
created: 2026-12-24
---
# LEST's Testing Rules vs. Our RE Rules
> **Draft for Chris's review; nothing here is adopted yet.** A one-person C64 game written with Claude arrived independently at much of our rulebook. This page lines the two up, names what LEST has that we don't, and proposes four additions.

**Source:** [needlestack/lest-c64](https://github.com/needlestack/lest-c64), read 2026-12-24: `docs/TESTING.md` (in part), `docs/MERGING.md`, `CLAUDE.md`, commit messages. Ours: [RE lessons](./re-controller-lessons.md).
**Links:** [LEST (C64)](../research/gaming/lest-c64-character-mode-3d.md) · [The RE Build Tool](./re-controller.md) · [Lessons](./re-controller-lessons.md) · [The Anchor Method](./anchor-method.md) · [Oracles Are Objective Functions](../research/oracles-as-objective-functions.md) · [An AI Speedruns NES Zelda](../research/gaming/zelda-ai-speedrun-harness.md)

> **Chris:** *"LEST seems very similar to many of the development rules we have made and enforced here too."*

## The structural difference
**RE has an original; LEST does not.** Our floor is the ROM: a lower artifact that settles every dispute. LEST is a new game, so it had to *build* its floor: an exact raycast to score pictures against, plus the owner's eye. Many differences below follow from that.

## Same rule, reached separately

| Ours | LEST's version | Its scar |
|---|---|---|
| A learned fact carries its cause or it isn't recorded | *"The list turned out not to be evidence"* | "Predicted pivot (-13%)" sat on the do-not-retry list with no commit, date or definition. Re-measured, the idea cut rays by 34% (`a790d6d`) |
| Fix the instrument, not the game | Tools exist *"because the obvious way to check something was misleading"* | One profiling session found three instrument bugs, *"all of which produced confident wrong numbers"* (`76bea6d`) |
| Oracle tests prove reach | A pinned view never runs the new code path | The old test *"would have passed with both of them completely broken"* (`ab086c3`) |
| Plant a fault | *"The detector is not vacuous"* | A deliberately crippled search scored 100% missed (`a790d6d`) |
| Ground before theorizing | *"Dump … before theorising"* | *"I had theorised through several wrong explanations first; the values settled it in three runs"* (`27c0ab4`) |
| A silent tool failure is not data | Check the exit status | A failed build left the old disk in place, which *"looked exactly like a successful no-op rebuild"* (`643f08d`) |

**A written rule is not enforcement.** The stale-disk trap cost LEST a measurement three times, and by the third it was *"already written down"* (`56788b9`). What fixed it was printing the disk's checksum on every build. That is our own rule-versus-hook distinction.

The first row bears on us directly. We also keep DO-NOT-RETRY lines. LEST shows the failure mode: a rejected idea may only have been a bad *implementation* of it. Its first version had no motion model, and that is what lost.

## What LEST has that we don't state
1. **A question → tool table.** Thirteen questions, one named tool each, and a list of what does *not* count: a workload made up for the occasion, a single-level build, *"it looked fine."*
2. **A held-out half.** The flicker tool runs 120 paths, split into a tuning half and a held-out half, and a change must improve both.
3. **A bar for "worth it."** A speed change needs 5%, because smaller ones can't be seen and still cost a review. The reasoning is written beside the number so it can be changed for the right reasons.
4. **The eye can veto but not approve.** "It looked fine" is not a test. Yet one change passed the tools, 70% less wall flicker and 17% faster than v1.0.1, and the owner found a broken corner within minutes. An appearance change now needs the tools *and* his walkthrough.

## What we have that I didn't see in LEST
- **Independence by altitude.** We verify against a lower artifact, not another opinion at the same level. LEST's exact model is the nearest thing. It scored pictures from August, on six views; the 2,000-view version came in December.
- **Blind re-derivation, then grading.** Two independent passes, compared afterward.
- **Provenance ranking** of sources, from self-decoded ROM down to walkthroughs.

*(I read TESTING.md only in part, so "didn't see" is not "absent.")*

## The case that tests both rulebooks
A change cut wrong pixels from 914 to 884. The next cut them to 866 and was reported as more accurate. A bigger check, 217,600 rays against exact arithmetic, showed it was slightly worse. The correction: *"I failed to apply the same scepticism to a number that flattered a change I had just built"* (`85ba2e3`).

Our nearest rule is *a perfect score is a red flag*. This is the everyday version: **a small, welcome improvement on a small sample.**

## Proposed additions (for Chris to accept, edit or reject)
1. **DO-NOT-RETRY lines name what was tried, the measurement, and what would reopen it.** This extends the cause rule to our own dead-end lists.
2. **Doubt a welcome number as hard as an unwelcome one.** Before crediting a small gain, re-check it on a larger or different sample. This is symmetric grounding applied to our own metrics.
3. **Hold out half of any search or tuning set.** The natural first users are the NA1 benches and the Mappy search.
4. **The human eye vetoes; it does not approve.** For rendered output, require both the oracle and a look.

**Not proposed:** the 5% bar. It suits a finished engine where changes compete with a reviewer's time. In RE, a one-byte correction can matter.

## Open Questions
- Do any of our existing DO-NOT-RETRY lines lack a measurement? An audit would show whether proposal 1 fixes a real problem.
- Do the NA1 benches already separate tuning seeds from test seeds? Not checked for this draft.

## Tags
[methodology](../tags/methodology.md) · [reverse-engineering](../tags/reverse-engineering.md) · [agents](../tags/agents.md) · [grounding](../tags/grounding.md)
