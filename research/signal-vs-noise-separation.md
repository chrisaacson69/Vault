---
status: active
created: 2026-11-29
published: true
layout: layouts/page.njk
title: "Signal vs Noise, and Signal vs Signal — Why Vocalizations Decode and Stems Don't"
---
# Signal vs Noise, and Signal vs Signal — Why Vocalizations Decode and Stems Don't
> Chris's observation (2026-11-28): networks pick up **subtle** differences in animal vocalizations,
> while the vault's music work finds layers hard to pull apart. His read: a vocalization is one
> "channel" and music is several layered ones, but the lesson is that a network *can* separate signal
> from noise. That holds. Four distinctions say where it carries over to music, and one untested
> proposal follows from them.

**Links:** [Animal Communication AI](./animal-communication-ai.md) (parent, where this section started) · [Cats](./animal-communication-cats.md) (the purr and meow evidence) · [Eyes and Ears for LLMs](./eyes-and-ears-for-llms.md) (G7 stem plan and the Demucs `other` hazard) · [DJ Blend Tool Test Plan](./dj-blend-tool-test-plan.md)

**Source:** the animal-communication ingests of 2026-11-28/29 (raw paths on the [parent page](./animal-communication-ai.md)); music side from [Eyes and Ears](./eyes-and-ears-for-llms.md).

## The music side
Demucs' `other` stem lumps pads, leads, arps and FX together, and bleed passes through into the stems
(the [G7 hazard](./eyes-and-ears-for-llms.md)).

## Four distinctions
1. **Detecting vs. reconstructing.** Every animal result is *discriminative*: given a label, find the
   difference. Stem separation is *generative*: rebuild each source from the sum. Spotting that
   something changed is a much smaller ask than returning it intact.
2. **Noise vs. a competing signal.** Barn or room noise is uncorrelated with the call. Music's layers
   are correlated *on purpose*: same key, same grid, overlapping harmonics. Separating a call from noise
   is the easy case; separating signal from signal is the hard one. **Bioacoustics hits the hard case
   too, and solves it by hand:** a hydrophone off Dominica returns several sperm whales clicking over
   each other plus ocean noise. Project CETI's team picked the clicks out one whale at a time before any
   model saw them (Dan Grib video, 2026-11-28). The animal field's stem-separation problem is real, and
   its current answer is human labor.
3. **The label is the relevance.** Each model saw subtle differences because its training label
   *named that difference*, the cat-cafe lesson in machine form. Demucs was never given a label that
   separates pad from lead (it was trained mostly on rock/pop four-stem splits), so it had no reason to
   learn the distinction. The cat data shows the same flip on one recording set: for *which cat*, the
   purr is signal (85% identification vs. 63% from meows) and the meow's variability is noise; for
   *what it wants*, the reverse.
4. **Separation by ablation against a labeled effect.** The begging purr hides a ~380 Hz cry-like
   component inside one vocal channel. It was found by asking what makes the purr urgent, and confirmed
   by filtering it out (urgency drops). That's a working recipe for the music case: name the effect,
   then find the component whose removal kills it, rather than unmixing blind.

## What carries over to the music project (a proposal, not tested)
Where a separator can't separate, a small **discriminative probe on the mix** may still *detect*:
"the lead changed here", "a pad entered at bar 33". That's the probe-on-pretrained-embedding pattern
the audio translator already prefers. It wouldn't give G7 clean training stems, but it could label the
events the separator smears.

## Open Questions
- Does a discriminative probe on the full mix detect layer events (lead change, pad entry) that Demucs'
  `other` stem smears? It's cheap to test on the G7 pilot tracks once they're on the GPU box, against
  hand-marked bars.
- Is there a bioacoustic separator (overlapping callers) mature enough to borrow, or is hand-picking,
  as at CETI, still the field's standard? Check before assuming either.

## Tags
[audio-processing](../tags/audio-processing.md), [machine-learning](../tags/machine-learning.md), [music](../tags/music.md), [grounding](../tags/grounding.md)
