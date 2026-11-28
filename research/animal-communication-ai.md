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

**Source:** [Observator: *An AI Talked to a Bird. The Bird Talked Back.*](../raw/videos/2026-11-19%20observator-ai-talked-to-a-bird.md) ([YouTube](https://www.youtube.com/watch?v=TCTKx5gwj88), 2026-11-19, creator captions, cites its sources) · [MakeDos: *AI spoke to a cat. The cat answered back.*](../raw/videos/2026-11-26%20makedos-ai-spoke-to-a-cat.md) ([YouTube](https://www.youtube.com/watch?v=RGBGBm71f3Y), 2026-11-26, ASR captions only, so names are misspelled in the raw)

**Links:** [Eyes and Ears for LLMs](./eyes-and-ears-for-llms.md) (animal sound as a fourth grounding regime) · [The Rosetta Stone Method](../method/rosetta-stone-method.md) ("animals have no Rosetta Stone": the method's precondition, missing) · [The LLM Grounding Problem](./llm-grounding-problem.md) (next-sound prediction = fluency without reference) · [Oracles Are Objective Functions](./oracles-as-objective-functions.md) · [LLMs as Praxeological Actors](./economics/llm-praxeology.md) (the animal borderline; Koko caveat) · [The Translation Problem](./philosophy/logic-and-math/the-translation-problem.md) · [PyTorch Audio Learning](../projects/pytorch-audio-learning/README.md) (same toolchain: spectrogram → classifier)

## Status of the claims
Popular-science videos, not papers. The finch conversation result is a **bioRxiv preprint (2026),
not peer reviewed**, and the video says so. Numbers below are as reported on screen. They are pointers
to the primary work, not verified figures. The Observator description lists primary links (in the raw
frontmatter); the MakeDos video lists none.

## The ladder: what each level needs as its oracle

| Level | Example (as reported) | Oracle | Verdict |
|---|---|---|---|
| **1. Form** | CETI: ~9k sperm-whale codas → "phonetic alphabet" (2024), vowel-like units (Apr 2026); WhAM generates novel codas; Moelk's 16 cat sound patterns (1944) | none beyond the signal itself | structure found; **WhAM output is never played to whales because nobody knows what it says** |
| **2. Timing** | Earth Species Project: AI trained on >1M zebra finch calls replies live; birds keep the exchange going; a looped real recording does *not* | playback response vs. a control | the turn-taking is real; **content unknown** ("learned the rhythm, not the meaning") |
| **3. State / context** | pigs: 7k calls, 400 animals, good vs. bad context 92% (Copenhagen 2022); dogs: playful vs. aggressive, age and breed ~70% (Michigan 2024, reused a *human-speech* model); Milan: 440 meows, 21 cats, 3 situations ~96% in lab, dataset public; feline grimace from face, >70% (Haifa 2022/2024) | the recorded situation label | **works, because it's supervised.** This is classification, not translation |
| **4. Reference (names)** | elephants: ~500 rumbles, AI predicts the addressee above chance; playback draws the named elephant (Pardo 2024); dolphin signature whistles answered only when it's your own (St Andrews 2013); cats look longer when the face doesn't match a housemate's name (Kyoto 2022; the effect vanishes in cafes with 30+ cats) | who was addressed + playback | strong: two independent oracles agree |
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
- **No Rosetta Stone = no bilingual anchor.** The [Rosetta method](../method/rosetta-stone-method.md)
  works only when the same known text exists in both scripts. Animal communication has no parallel
  corpus. Rungs 3–5 *manufacture* partial ones: situation labels, the addressee, playback.
- **The meow inverts the problem.** Adult cats barely meow to each other. The meow is a kitten call
  retained for humans (Nicastro 2004: house-cat meows are shorter and rated more pleasant than the
  African wildcat's), and cats respond to *their own* human's cat-directed speech but not a
  stranger's. Each cat–owner pair builds a private code, so a universal cat dictionary may not exist
  to be found.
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
- Cat video ASR spellings to check against primary papers before citing: "Shaho Takagi" (likely Saho
  Takagi), "Mildred Molk" (likely Mildred Moelk), "Charlotte de Winton" (likely Charlotte de Mouzon).

## Tags
[ai](../tags/ai.md), [grounding](../tags/grounding.md), [machine-learning](../tags/machine-learning.md), [audio-processing](../tags/audio-processing.md), [llm-limitations](../tags/llm-limitations.md)
