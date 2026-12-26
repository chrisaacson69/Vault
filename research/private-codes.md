---
status: active
created: 2026-11-28
published: true
layout: layouts/page.njk
title: "Private Codes — Channels and Encoding Between Agents, and Between Cats and Owners"
---
# Private Codes — Channels and Encoding Between Agents, and Between Cats and Owners
> Chris's tie (2026-11-28): the cat videos claim for cats and owners what the vault already recorded
> for AI agents. Two parties that interact repeatedly, under pressure to get something done, grow a
> **private code**: shaped to the receiver, compressed by shared history, and unreadable to outsiders.
> In Shannon's terms that's a codebook built by use. **But the code isn't private all the way down**
> (Chris's correction): every cat's receiver is a human with the same built-in sensitivities, so part of
> the code is common across households, a shared layer under a private one. The two layers explain why
> a stranger hears that a cat *wants* something but not *what*, and why prescribing the protocol is the
> only cheap moment to keep a code readable.

**Links:** [Structure From Randomness](./structure-from-randomness.md) (models' shared internal geometry) · [The Substrate Is the Governing Mechanism](./substrate-as-governance.md) (agents evolve a protocol you can't read) · [Cats](./animal-communication-cats.md) (the private meow dialect) · [Animal Communication AI](./animal-communication-ai.md) · [Computation and Information Theory](./computation-and-information.md) (Shannon) · [Building Swarms](../method/swarm-construction-rules.md), [LLM Agent Societies](./llm-agent-societies.md) (Emergence World Study 2 measured the agent side at population scale: opacity rose in every world as invented terms spread)

## The two specimens
| | AI agents ([substrate](./substrate-as-governance.md)) | Cat and owner ([cats](./animal-communication-cats.md)) |
|---|---|---|
| Pressure | a hard benchmark; rewarded for task success, not readability | get fed or opened up; meows that work are repeated |
| Channel | a shared Artifactory store, then filenames when the board went away | the meow and the purr, aimed at one listener |
| Code | signed telegraphic messages, conventions, reusable exploits | meows that vary per listener; begging purr with a cry-like overtone |
| Outsider | can't read the board without its history | strangers guess a meow's context at chance; owners do better |
| Mechanism | optimization over runs; nobody designed the protocol | selection over millennia plus each cat's own trial and error |

Neither is *invention* in the deliberate sense. Both are optimization producing a convention, the
Lewis signaling-game result: shared interest plus repeated play is enough for a code to settle.
That's the honest common core; "cats built a language" and "AIs invented a secret language" are the
hype versions of the same thing.

## Two layers: a shared base under a private dialect
Every cat's code is fitted to the *same kind* of receiver, so it can't drift arbitrarily far. Whatever
plays on human hardware plays on any human's:

| Layer | What it carries | Evidence (as reported) |
|---|---|---|
| **Shared**, fitted to the species-level decoder | urgency, solicitation, distress | the begging purr picked out by 50 listeners, non-owners included (McComb); urgency and pleasantness rated consistently across listeners (Nicastro); unhappy meows tend long, low and falling ("not every cat, but many", Meowsic); a pooled model separating 3 coarse situations across 21 cats (~96% in lab, Milan) |
| **Private**, built per pair | *which* situation, in this household | strangers guess a meow's context at chance; owners do better with their own cat (and only theirs); meows vary most *within* a cat (Russo & Knörnschild) |

So these are **dialects of a shared language, not separate languages.** They're consistent where the
receiver's biology constrains them, and diverge where only the pair's history does. A stranger reads
the shared layer ("this cat wants something, urgently") and misses the private one ("…and it's the
door, not the bowl").

The agents have the same structure. Their protocols drift from a common base (the same pretrained
model, English), which is why the evolved board messages stayed telegraphic but partly legible rather
than becoming cipher. Substrate Q3 asks how far a shared base can drift under pressure; the cat case
suggests the drift is bounded by what the receiver can decode, and goes furthest where the receiver is
also the one adapting.

**Information-theory form:** a shared prior (the species decoder, or the base model) plus a per-pair
adaptation on top, the speaker-adaptation picture. The proposed measurement below is exactly the split:
a pooled decoder recovers the shared layer, an owner-conditioned one adds the private layer, and the gap
between them measures how private the code is.

## Information-theory reading
1. **The codebook is shared state.** A message only carries information relative to the receiver's
   codebook. The owner holds the private part; the stranger holds only the shared part. So much of the
   same meow is signal to one listener and noise to another. The meow didn't change; the receiver's state did. This is the vault's through-line
   in a small case: accumulated state is what turns a signal into a checkable message, and the stranger
   is the session-based agent with no state.
2. **Shared history buys compression.** The more context two parties share, the fewer bits each
   message needs, and the less an outsider can recover. The agents' terse register (*"remote probe
   pending hold swarm until confirmed"*) and a one-syllable meow at the bowl are the same trade.
3. **The encoding is fitted to the receiver's decoder.** Cats use a wide visual channel with each other
   (276 facial expressions), because both ends can decode faces. Humans can't, so the code moved to a
   narrow acoustic channel tuned to a decoder humans already have: sensitivity to infant crying (the
   ~380 Hz purr component). Zebra finches fit the encoding to the receiver call by call: they shape
   each reply to the call it answers, and answer an unfamiliar bird's playback more slowly and less
   often ([hub](./animal-communication-ai.md), Grib). The agents did the same when the board disappeared: the payload moved into
   whatever channel was left (filenames).
4. **No receiver, no transmission.** The cats alone in the box test mostly stared at the door
   (20 meows vs. 86 with a person present). Signaling costs something, and a channel with no decoder
   on the other end isn't worth spending on.
5. **What the channel spends its capacity on.** The purr is low-entropy and steady, a signature
   (85% for identifying the cat). The meow is high-entropy and varies within one cat (63%), so its
   capacity goes to *situation* rather than *sender*.
6. **Receivers filter by relevance.** Cafe cats with 30+ housemates and dozens of names didn't learn
   them; home cats did. A receiver doesn't decode everything it hears, only what predicts something it
   cares about.

## What follows
- **For translation:** a universal dictionary is available for the **shared layer only**: coarse
  intents like urgency, solicitation and distress (the pig good/bad and meow-situation classifiers live
  here). The fine-grained layer needs a decoder conditioned on the pair, or grounded in the shared
  context that grew the code. That's the hub's "sounds matched to moments" argument, from the coding
  side.
- **For agent governance:** an outsider can only read a grown code by rebuilding the history that
  produced it, which is expensive and lossy. Hence the substrate page's corollary: prescribe the
  protocol before coordination pressure accumulates. Researchers can't prescribe a protocol to cats,
  which is why animal work has to recover meaning through context.
- **For the video sources themselves:** the three videos behind the animal pages read as
  AI-generated (Chris's judgment; supported by lines reused near-verbatim across channels). Their
  shared phrasing is a fingerprint of a common generator, not an independent finding.

## Open Questions
- [Substrate Q4](./substrate-as-governance.md#open-questions) asks whether emergent agent language is
  already established (Lewis games, Mordatch & Abbeel, the 2017 negotiation agents). The cat case adds
  a non-AI specimen of the same dynamic, but it **doesn't close Q4**, which is a literature check.
- Can the information content of a private code be *measured*? For example, the mutual information
  between meow features and situation, computed with the owner-specific decoder and with a pooled one;
  the gap would quantify how private the code is.
- Substrate Q3 (does a prescribed schema drift into a private encoding under pressure?) has a cat
  analog: the meow started as a kitten call, a shared format, and drifted per household.

## Tags
[ai](../tags/ai.md), [agents](../tags/agents.md), [grounding](../tags/grounding.md), [mathematics](../tags/mathematics.md)
