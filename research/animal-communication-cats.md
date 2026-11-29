---
status: active
created: 2026-11-28
published: true
layout: layouts/page.njk
title: "Cats — Faces for Each Other, a Voice Built for Us"
---
# Cats — Faces for Each Other, a Voice Built for Us
> Adult cats talk to each other mostly with their faces (276 coded expressions). The meow is aimed at
> humans. It's tuned to each listener, varies within a single cat, and carries less "which cat" than the
> purr does. The cat case gives the [hub](./animal-communication-ai.md) three sharp results: learning
> filtered by relevance, a cry-like component hidden *inside* one vocal channel, and a multimodal model
> beating its own audio-only version.

**Source:** [MakeDos: *AI spoke to a cat*](../raw/videos/2026-11-26%20makedos-ai-spoke-to-a-cat.md) ([YouTube](https://www.youtube.com/watch?v=RGBGBm71f3Y)) · [Mike Dino: *AI Listened to Cats. Scientists Didn't Like What It Heard*](../raw/videos/2026-11-20%20mike-dino-ai-listened-to-cats.md) ([YouTube](https://www.youtube.com/watch?v=j5sz2tT6kxA), 2026-11-20). Both are ASR-captioned and list no sources.

**Links:** [Animal Communication AI](./animal-communication-ai.md) (parent) · [Eyes and Ears for LLMs](./eyes-and-ears-for-llms.md) · [Oracles Are Objective Functions](./oracles-as-objective-functions.md)

## Independence check — two videos, maybe one source
Both channels close with the same line ("On this channel, we listen to animals") and cite
overlapping studies (Kyoto names, Saito, Haifa grimace, the no-universal-dictionary
result). Treat them as **one producer's two scripts, not two confirmations**, the same finding as
Board Odds copying Perfect Play's template ([sim channels](./gaming/sim-channels/README.md)). They
corroborate each other only where they report *different* studies. Chris reads all three animal
videos as **AI-generated** (same fingerprints, same sound). The near-verbatim reuse is consistent with
that: a common generator, not a common finding.

## Findings (as reported; status in brackets)
- **Faces are the cat-to-cat channel.** CatFACS coding of 53 cafe cats (Scott & Florkiewicz, LA):
  26 movements → 276 expressions, ~half in friendly contexts, over a third before fights, the rest
  context-dependent. A Haifa model predicts friendly vs. fight from faces: >3/4 hand-coded, ~2/3 from
  automatic points. Friendly cats mirror each other's ear movements. *What each expression means is
  unknown*, so this is rung 1 (form) on the visual channel.
- **The meow has a target.** São Paulo, 38 talkative cats, treat in a sealed box: 86 meows with a
  person present vs. 20 alone (odds of a meow ×16), with gaze alternating person → box → person.
  Alone, they mostly stared at the door. [small, hand-picked sample; authors' own caveat]
  Ankara: cats greeted male owners with more vocalizations (>4 vs. <2 in 100 s). [cause unknown]
- **A private dialect on a shared base.** Strangers guess a meow's *context* at chance; owners do
  better with their own cat. But urgency and solicitation read across households: non-owners pick out
  the begging purr, and urgency ratings agree. Cats share a human receiver, so the dialects share a
  layer. A universal dictionary is plausible for coarse intent, not for the specific situation
  ([two layers](./private-codes.md#two-layers-a-shared-base-under-a-private-dialect)).
- **Learning filtered by relevance** (Chris's emphasis). Kyoto: house cats learned humans' names for
  their housemates without teaching (a mismatched face drew a longer stare). The effect was stronger
  with bigger families and longer residence, and absent in cafes. Saito: a cat habituates to words that
  sound like its name and re-orients to its real name, *even from a stranger*. So name recognition
  generalizes across speakers, but *responsiveness* is owner-weighted: an owner's voice revived cats
  that had tuned out strangers (11 of 15), and cat-directed speech worked only from the owner.
- **The solicitation purr hides a cry** (McComb, Sussex 2009). A begging purr carries a high
  component (~380 Hz, near an infant cry) on top of the steady low hum. Fifty listeners, non-owners
  included, could pick the begging purr. **Filter that component out and the same purr sounds less
  urgent.** Mostly seen in one-cat/one-owner homes.
- **Meow-Omni** (UCL + Chinese collaborators): a multimodal model (video + audio + motion sensors)
  choosing among ~30 intents. 71% on 4-way multiple choice (chance 25%); **audio-only variants scored
  lower.** [the team built its own benchmark] The video's line: *you are the audio-only model*.
- **Pain from the face.** Montreal's Feline Grimace Scale (2019; 5 signs, 0–2 each, ≥4/10 → analgesia);
  a 2023 model on >3,000 photos: 95.5% pain vs. no pain. Haifa's figures (>70%, ~2/3 on video) are a
  different team, data and task; don't average them.
- **Purr = signature, meow = negotiation** (Russo & Knörnschild). With speech-processing methods,
  identifying which cat: purrs 85%, meows 63% (276 meows). Compared with five wild felids, house-cat
  meows are far more variable, mostly *within* a cat. The meow carries less identity and more
  situation.
- **Context.** Shamley Green GPS collars (BBC/RVC): neighbors timeshare territory, and some cats eat
  at other houses. Genomes of 87 cats (*Science*): domestic cats reached Europe ~2,000 years ago. That
  doesn't contradict MakeDos' ~9,500-year Cyprus burial, which is the earlier Near-East partnership.
  Slow blink (Sussex 2020): cats return it and approach strangers who do it.

## What the hub takes from this
- **Which part is "signal" depends on the label.** For *who is this cat*, the purr is signal and the
  meow's variability is noise. For *what does it want*, the reverse. Same recordings, opposite split.
  That's point 3 of the hub's [signal-vs-noise section](./animal-communication-ai.md#signal-vs-noise-and-signal-vs-signal-chris-2026-11-28).
- **A stem inside one channel.** The 380 Hz component is a separable layer inside a single
  vocalization, found by asking what makes the purr urgent, then confirmed by removing it. That's
  separation done as an *ablation against a labeled effect*, not blind unmixing.
- **The private dialect is a codebook built by use**, the same dynamic as agents evolving their own
  protocol. The channel and encoding view is in [Private Codes](./private-codes.md).
- **Context beats the channel alone.** Meow-Omni's audio-only gap is the hub's "sounds matched to
  moments" claim, with a number attached.

## Tags
[ai](../tags/ai.md), [grounding](../tags/grounding.md), [machine-learning](../tags/machine-learning.md), [audio-processing](../tags/audio-processing.md)
