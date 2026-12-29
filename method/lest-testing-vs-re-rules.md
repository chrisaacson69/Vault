---
status: active
created: 2026-12-24
---
# When There Is No Oracle: LEST's Testing Rules and Ours
> With no lower artifact to check against, build a measure, then distrust it. Four rules for doing that, adopted 2026-12-24 into the [RE lessons](./re-controller-lessons.md#when-there-is-no-lower-oracle). NA1 already practised two of them; LEST, a one-person C64 game written with Claude, reached them separately.

**Source:** [capture](../raw/videos/2026-12-24%20koda-lest-c64-game-shouldnt-be-possible.md) · [needlestack/lest-c64](https://github.com/needlestack/lest-c64), read 2026-12-24: `docs/TESTING.md` (in part), `docs/MERGING.md`, `CLAUDE.md`, commit messages. Ours: [RE lessons](./re-controller-lessons.md) and `na1-decompiler/docs/synthesis-frontier.md` (#120, #133, #160).
**Links:** [What Keeps Coming Up — lessons across projects](./lessons-across-projects.md) · [NA1 project — why, findings, lessons](../projects/game-annotation/nes/na1/README.md) · [LEST (C64)](../research/gaming/lest-c64-character-mode-3d.md) · [The RE Build Tool](./re-controller.md) · [Lessons](./re-controller-lessons.md) · [The Anchor Method](./anchor-method.md) · [Oracles Are Objective Functions](../research/oracles-as-objective-functions.md) · [An AI Speedruns NES Zelda](../research/gaming/zelda-ai-speedrun-harness.md) · [Repairing LLM Code](../research/repairing-llm-code.md) · [Contract vs. Substrate](../research/contract-vs-substrate.md) · [NA1 session: measurement](../logs/2026-12-04-na1-measurement.md) · [risk-table-lab](../projects/risk-table-lab/README.md) (building an oracle by shrinking the game)

> **Chris:** *"LEST seems very similar to many of the development rules we have made and enforced here too."*
>
> *"we are already doing the 'dont trust a welcome number' in our na1 testing already.. I think the rules are also nice when we dont have an oracle which was an open question IIRC."*

## The four rules
Each one guards against a different way a home-made measure fails.

| The measure fails because | Rule | Where it was learned |
|---|---|---|
| The gain is luck | **Doubt a welcome number as hard as an unwelcome one.** Re-check it on a larger or different sample. | NA1 #120: the same player won 172-192 of 240 boards when only the dice changed. LEST `85ba2e3`, below |
| You tuned to the test | **Search on one set, confirm on another.** Keep a holdout that never chooses anything. | NA1 #133 opened seeds 8000-8019 to test for a winner's curse. LEST splits its 120 flicker paths in half |
| It misses what matters | **The human eye vetoes; it does not approve.** Require both the measure and a look. | LEST: a change passed the tools, and the owner found a broken corner within minutes |
| A bad attempt was filed as a bad idea | **DO-NOT-RETRY lines name what was tried, the measurement, and what would reopen it.** | LEST `a790d6d`: a "rejected" idea, re-measured, cut rays by 34% |

**A holdout wears out.** NA1's #160 found that eight of its twenty holdout seeds had been used to pick the very rules being tested. Those boards showed +27 of 384 games; the clean ones, +14 of 576. Once a case has helped choose, it is a tuning case.

## Where this applies, and where it doesn't
NA1 has both situations at once. The ROM settles the mechanics. Nothing in it says what good play is, so win rate is a measure we built, and it needs these rules.

They need something to count or look at, so they fit a strategy, a renderer or a tuned search. They help little with readability or intent, where [finding what the oracle is](../research/repairing-llm-code.md) is still the unsolved part. For naming, the older rule stands: with no lower oracle, stop.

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

## What LEST had that our lessons didn't state
1. **A question → tool table.** Thirteen questions, one named tool each, and a list of what does *not* count: a workload made up for the occasion, a single-level build, *"it looked fine."*
2. **A held-out half.** (NA1 did this in practice; the lessons page didn't say it.) The flicker tool runs 120 paths, split into a tuning half and a held-out half, and a change must improve both.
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

**Not adopted:** the 5% bar. It suits a finished engine where changes compete with a reviewer's time. In RE, a one-byte correction can matter.

## A third case: 600 hours of building games
A solo developer's lessons from building games with coding agents since August ([capture](../raw/videos/2026-12-25%20sologamedev-600-hours-building-games-with-ai.md)). Like LEST, he has no original to check against. This is one person's experience, not measurement.

Chris singled out three points:

- **Plan up front.** Have the AI ask you questions, say what you don't want, and define "done" before any code. Without that, the AI is grading its own homework. Then build the smallest version that tests the riskiest part. This is [specifying the objective](../research/oracles-as-objective-functions.md) as a daily habit.
- **Limit review.** Loop until no verified major issue remains, for at most three rounds, then report what is still open. Match testing to the size of the change: he has seen agents spend longer verifying a small visual tweak than making it.
- **Match the model to the task.** Use the cheapest model that does the job reliably, and move up when it struggles. We already had this as [swarm rule 12](./swarm-construction-rules.md). He adds that the lead agent can make the choice, and that a small task may be cheaper done by the lead than delegated.

**Also useful:** capture a burst of screenshots over about a second and ask a narrow question, such as which frames flicker. One still can't show a motion bug.

**Where ours is stricter:** his reviewer is a fresh agent with the original requirements. That removes the author's assumptions, but not errors the models share: two of our blind readers [agreed on the same wrong answer](../research/repairing-llm-code.md). More rounds don't fix that; a different oracle does.

## Open Questions
- Do any of our existing DO-NOT-RETRY lines lack a measurement? An audit would show whether proposal 1 fixes a real problem.
- ~~Do the NA1 benches already separate tuning seeds from test seeds?~~ **Resolved 2026-12-24** → yes, seeds 8000-8019 since #133, with the overlap noted [above](#the-four-rules).
- Does the Mappy search hold anything out? Not checked.

## Tags
[methodology](../tags/methodology.md) · [reverse-engineering](../tags/reverse-engineering.md) · [agents](../tags/agents.md) · [grounding](../tags/grounding.md)
