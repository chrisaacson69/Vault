---
status: active
created: 2026-11-28
published: true
layout: layouts/page.njk
title: "Animal Communication AI — Pattern Is Cheap, Meaning Needs an Oracle"
---
# Animal Communication AI — Pattern Is Cheap, Meaning Needs an Oracle
> Sixty years of trying to teach animals *our* language produced copies of form without meaning
> (Peter the dolphin, Nim, Koko). AI flipped the question to learning *theirs* from data. The result
> splits along the vault's usual line: models find structure in animal sound easily, and the results
> that hold up are exactly the ones with an **oracle**: a labeled situation, a playback response, a
> known meaning. The cleanest result in the source material is a *failure*: an animal-communication
> model run on human babies, where the meanings are known, produced clusters that didn't match them.

**Source:** [Mike Dino: *AI Listened to Cats*](../raw/videos/2026-11-20%20mike-dino-ai-listened-to-cats.md) ([YouTube](https://www.youtube.com/watch?v=j5sz2tT6kxA), 2026-11-20, ASR) · [Observator: *An AI Talked to a Bird. The Bird Talked Back.*](../raw/videos/2026-11-19%20observator-ai-talked-to-a-bird.md) ([YouTube](https://www.youtube.com/watch?v=TCTKx5gwj88), 2026-11-19, creator captions, cites its sources) · [MakeDos: *AI spoke to a cat. The cat answered back.*](../raw/videos/2026-11-26%20makedos-ai-spoke-to-a-cat.md) ([YouTube](https://www.youtube.com/watch?v=RGBGBm71f3Y), 2026-11-26, ASR captions only, so names are misspelled in the raw)

**Links:** [Cats](./animal-communication-cats.md) (sub-page) · [Private Codes](./private-codes.md) (pair-specific codes as codebooks; why a universal dictionary is mis-posed) · [Eyes and Ears for LLMs](./eyes-and-ears-for-llms.md) (animal sound as a fourth grounding regime) · [The Rosetta Stone Method](../method/rosetta-stone-method.md) ("animals have no Rosetta Stone": the method's precondition, missing) · [The LLM Grounding Problem](./llm-grounding-problem.md) (next-sound prediction = fluency without reference) · [Oracles Are Objective Functions](./oracles-as-objective-functions.md) · [LLMs as Praxeological Actors](./economics/llm-praxeology.md) (the animal borderline; Koko caveat) · [The Translation Problem](./philosophy/logic-and-math/the-translation-problem.md) · [PyTorch Audio Learning](../projects/pytorch-audio-learning/README.md) (same toolchain: spectrogram → classifier)

## Status of the claims
Popular-science videos, not papers. The finch conversation result is a **bioRxiv preprint (2026),
not peer reviewed**, and the video says so. Numbers below are as reported on screen. They are pointers
to the primary work, not verified figures. The Observator description lists primary links (in the raw
frontmatter); the MakeDos video lists none. **The videos aren't independent.** MakeDos reuses
Observator's script beats almost line for line ("we stopped being the teachers, we became the
students"; "none of this is talking to [animals]… might matter more than any word"; the
"ready to hear it" close). MakeDos and Mike Dino share a sign-off line. Count corroboration only
where they cite *different* studies. Chris reads them as AI-generated videos; the shared phrasing is the
fingerprint. Treat them as a derived summary and trace any claim the vault leans on to its primary
paper.

## The ladder: what each level needs as its oracle

| Level | Example (as reported) | Oracle | Verdict |
|---|---|---|---|
| **1. Form** | CETI: ~9k sperm-whale codas → "phonetic alphabet" (2024), vowel-like units (Apr 2026); WhAM generates novel codas; Moelk's 16 cat sound patterns (1944) | none beyond the signal itself | structure found; **WhAM output is never played to whales because nobody knows what it says** |
| **2. Timing** | Earth Species Project: AI trained on >1M zebra finch calls replies live; birds keep the exchange going; a looped real recording does *not* | playback response vs. a control | the turn-taking is real; **content unknown** ("learned the rhythm, not the meaning") |
| **3. State / context** | pigs: 7k calls, 400 animals, good vs. bad context 92% (Copenhagen 2022); dogs: playful vs. aggressive, age and breed ~70% (Michigan 2024, reused a *human-speech* model); Milan: 440 meows, 21 cats, 3 situations ~96% in lab, dataset public; feline grimace from face, >70% (Haifa 2022/2024) | the recorded situation label | **works, because it's supervised.** This is classification, not translation |
| **4. Reference (names)** | elephants: ~500 rumbles, AI predicts the addressee above chance; playback draws the named elephant (Pardo 2024); dolphin signature whistles answered only when it's your own (St Andrews 2013); cats look longer when the face doesn't match a housemate's name (Kyoto 2022). Learned from hearing *humans* say the names, stronger with more family members, absent in cafes with 30+ cats; a cat recognizes its own name even from a stranger, but responds more strongly to its owner | who was addressed + playback | strong: two independent oracles agree |
| **5. Meaning** | Julie Elie (2026 Coller Dolittle Prize): 11 finch call types (hunger, aggression, bonding…); birds' errors confuse **similar meanings, not similar sounds** | the animal's own confusion pattern | the only rung-5 claim. Its check is behavioral, not acoustic |

**The baby test (Tel Aviv, 2026)** is the calibration run every rung-1 claim lacks. Point the same kind
of model at a species whose meanings we know. It clustered infant sounds, and the clusters didn't line
up with what the babies wanted: similar sounds didn't mean the same thing, and same-meaning sounds
weren't similar. That's **verification-independence** in one experiment. Test the method on a known
answer before trusting it on an unknown one. And it failed. Acoustic similarity is not semantic
similarity, which is exactly what Elie's confusion test shows from the other side.

## Why this fits the vault
- **Pattern without reference is the LLM problem, in another species.** DolphinGemma (Google + Wild
  Dolphin Project, 2025) *predicts the next sound like a chatbot predicts the next word*. That gives
  fluency, not grounding. See [the grounding problem](./llm-grounding-problem.md).
- **The proposed fix is the baby's fix, and the vault's.** Animal-borne cameras tie each sound to what
  the animal was doing ("millions of sounds to millions of moments"). That's grounding by binding the
  symbol to a measured world state, the same move as [transpiling into a grounded representation](./transpilation-as-grounding.md).
  The one measured instance: **Meow-Omni** (video + audio + motion) scored 71% on a 4-way cat-intent
  test, and its audio-only variants scored lower ([cats](./animal-communication-cats.md); self-built benchmark).
- **No Rosetta Stone = no bilingual anchor.** The [Rosetta method](../method/rosetta-stone-method.md)
  works only when the same known text exists in both scripts. Animal communication has no parallel
  corpus. Rungs 3–5 *manufacture* partial ones: situation labels, the addressee, playback.
- **Cats: faces for each other, a voice built for us** → [sub-page](./animal-communication-cats.md).
  Cats learn *our* words when the signal is worth learning (Chris's emphasis). House cats pick up
  humans' names for their housemates in small homes, but not in 30+-cat cafes, and they respond more to
  their owner. The meow is aimed at humans (86 vs. 20 meows with vs. without a person) and varies by
  listener. A shared layer (urgency, solicitation) reads across households, while the specific situation
is a per-household dialect. Cat-to-cat talk is mostly facial (276 coded
  expressions, meanings unknown). **The cat separates signal from noise by how relevant it is, not by
  loudness or repetition.**

## Signal vs noise, and signal vs signal (Chris, 2026-11-28)
Chris's observation: these models pick up **subtle** differences in vocalizations (pig context,
playful vs. aggressive barks, meow situation), while the vault's music work finds layers hard to pull
apart. The music side: Demucs' `other` stem lumps pads, leads, arps and FX, and bleed passes through
([Eyes and Ears, G7 hazard](./eyes-and-ears-for-llms.md)). His read: a vocalization is one "channel"
and music is several layered ones, but the lesson is that a network *can* separate signal from noise.
That holds, with two distinctions that say where it carries over:
1. **Detecting vs. reconstructing.** Every animal result here is *discriminative*: given a label, find
   the difference. Stem separation is *generative*: rebuild each source from the sum. Spotting that
   something changed is a much smaller ask than returning it intact.
2. **Noise vs. a competing signal.** Barn or room noise is uncorrelated with the call. Music's layers
   are correlated *on purpose*: same key, same grid, overlapping harmonics. Separating the call from
   noise is the easy case; separating signal from signal is the hard one. The animal-sound version of
   music's problem is several animals calling at once, and none of the source material addresses it.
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
**What carries over to the music project (a proposal, not tested):** where a separator can't
separate, a small **discriminative probe on the mix** may still *detect*: "the lead changed here",
"a pad entered at bar 33". That's the probe-on-pretrained-embedding pattern the audio translator
already prefers. It wouldn't give G7 clean training stems, but it could label the events the
separator smears.
- **Copying form is not using meaning, whichever direction you go.** Peter, Nim and Koko copied our
  signs (Terrace on Nim's tapes; Koko's handlers often decided what her signs meant). WhAM copies
  theirs. Same failure, mirrored.

## Open Questions
- Does any rung-1 result (CETI's alphabet, the finch AI's calls) survive a **known-meaning control**
  like the baby test? If a method can't recover meaning where we know it, what is its "alphabet"
  evidence of?
- Is Elie's confusion-matrix test (do errors track meaning or sound?) the general oracle for rung 5,
  and could it be run on CETI's codas via playback?
- Rung 4 is evidence on the vault's open animal-agency questions without settling them:
  [the instinct/reason bright line](./debates/wilson-objectivism-stance-dependence.md) (names
  suggest a continuum) and [animal consciousness](./philosophy/metaphysics/measurement-causality.md#open-questions).
  Do arbitrary learned names count as the "imputed motive" Mises allows animals in
  [the praxeology page](./economics/llm-praxeology.md)?
- Music: does a discriminative probe on the full mix detect layer events (lead change, pad entry)
  that Demucs' `other` stem smears? It's cheap to test on the G7 pilot tracks once they're on the GPU
  box, against hand-marked bars.

## Tags
[ai](../tags/ai.md), [grounding](../tags/grounding.md), [machine-learning](../tags/machine-learning.md), [audio-processing](../tags/audio-processing.md), [llm-limitations](../tags/llm-limitations.md)
