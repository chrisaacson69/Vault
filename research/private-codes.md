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
> In Shannon's terms that's a codebook built by use. It explains three things at once: why strangers
> decode at chance, why the "universal dictionary" target fails, and why prescribing the protocol is
> the only cheap moment to keep a code readable.

**Links:** [The Substrate Is the Governing Mechanism](./substrate-as-governance.md) (agents evolve a protocol you can't read) · [Cats](./animal-communication-cats.md) (the private meow dialect) · [Animal Communication AI](./animal-communication-ai.md) · [Computation and Information Theory](./computation-and-information.md) (Shannon) · [Building Swarms](../method/swarm-construction-rules.md)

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

## Information-theory reading
1. **The codebook is shared state.** A message only carries information relative to the receiver's
   codebook. The owner holds it; the stranger doesn't. So the same meow is signal to one listener and
   noise to another. The meow didn't change; the receiver's state did. This is the vault's through-line
   in a small case: accumulated state is what turns a signal into a checkable message, and the stranger
   is the session-based agent with no state.
2. **Shared history buys compression.** The more context two parties share, the fewer bits each
   message needs, and the less an outsider can recover. The agents' terse register (*"remote probe
   pending hold swarm until confirmed"*) and a one-syllable meow at the bowl are the same trade.
3. **The encoding is fitted to the receiver's decoder.** Cats use a wide visual channel with each other
   (276 facial expressions), because both ends can decode faces. Humans can't, so the code moved to a
   narrow acoustic channel tuned to a decoder humans already have: sensitivity to infant crying (the
   ~380 Hz purr component). The agents did the same when the board disappeared: the payload moved into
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
- **For translation:** if the code is pair-specific, the universal-dictionary target is mis-posed.
  The decoder has to be conditioned on the pair (like speaker adaptation) or grounded in the shared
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
