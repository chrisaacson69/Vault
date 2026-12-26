---
status: active
created: 2026-12-26
---
# Structure From Randomness — Rods, Discs and Converging Models
> Toss rods at random and most land near horizontal. Toss discs the same way and most land near vertical.
> Same randomness, opposite result, because **the shape of the thing tossed decides what the randomness shows**.
> Chris's tie (2026-12-26): this is the [Battleship](./gaming/battleship-board-analysis.md) result again, and it
> carries over to AI. Models trained on similar data converge, because the data is the shape. Expand the data
> and you get a different perspective, so convergence is not a ceiling on intelligence.

**Source:** [This Pile of Sticks Reveals a Strange Truth About AI](<../raw/videos/2026-12-26 action-lab-sticks-randomness-ai.md>) (The Action Lab, 2026-12-05) — <https://www.youtube.com/watch?v=1bzWdlIgvh8>
**Papers:** [Plato's Key](https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key) (Hazy Research; blog post read, linked paper not) · [Balestriero & LeCun, 2610.39302](https://arxiv.org/abs/2610.39302) (partly read) · [Correlated Errors in LLMs, 2506.07962](https://arxiv.org/abs/2506.07962) (abstract only) · [Agreement Overstates Evidence, 2609.22512](https://arxiv.org/abs/2609.22512) (abstract only)
**Links:** [The Anchor Method](../method/anchor-method.md) (where this applies in practice: only when spinning), [Battleship — 30 Billion Boards](./gaming/battleship-board-analysis.md) (the same mechanism, fully enumerated), [Symmetry Breaking](./philosophy/dynamics/symmetry-breaking.md) (its portable home), [The Three-Layer Method](./karpathy-three-layer-method.md) (its second-model critic), [Repairing LLM Code](./repairing-llm-code.md) (reader consensus is worthless), [Energy-Based Models](./energy-based-models.md) (JEPA), [Private Codes](./private-codes.md) (a shared layer under private ones), [Gödel Against Himself](../notes/godel-against-himself.md) (convergence without Platonism)

## The experiment
A rod is vertical in one way and horizontal in a whole circle of ways. A disc is the reverse. So with no
direction preferred, the count comes out lopsided, and it flips when the shape changes.

| Within ±20° | Near vertical | Near horizontal |
|---|---|---|
| Rods, his count (3 photos) | 3 | 59 |
| Discs, his count (2 photos) | 35 | 3 |
| Geometry alone | favored side ≈ 5.7 : 1 | |

The rods are more lopsided than geometry alone predicts (about a 1% chance), which may come from his
counting method or from how they fell. The direction, and the flip between shapes, are what geometry says.

## The control: a sphere
Chris (2026-12-26): toss spheres and they only ever show one position, in any number of dimensions. *"Maybe a
sphere is the 'null' shape?"* It is. A sphere has no orientation, so the same tosses leave nothing to count.
**No asymmetry, no result.**

Paint one dot on it and the line from center to dot behaves exactly like a rod. So the lopsidedness was in the
*space* all along, and the shape decides whether and how it can be seen. It takes both: in two dimensions
even a rod comes out 50/50.

The AI version is training on pure noise. If nothing goes with anything else, there is nothing to converge
*on*. The JEPA proof below has a similar condition: its shared answer is guaranteed only when some patterns
in the data stand out from the rest (a spectral gap).

## The same mechanism as Battleship
| | Battleship | Rods and discs | Trained models |
|---|---|---|---|
| Random input | uniform placement | uniform orientation | random starting weights |
| Shape | the bounded grid | rod or disc | the data, and what training asks of it |
| Why it's lopsided | 10 carrier placements cross the center, 2 a corner | a circle of ways against one | some things occur together, most don't |
| What emerges | the heat map | mostly horizontal, or mostly vertical | a shared geometry of meanings |

**Randomness doesn't supply the structure. It reveals the structure already in the shape and the space.** "Everything is
equally likely" at the level of tosses never meant every *outcome* is equally likely. The third column is an
analogy: training is optimization, not counting.

*Limit:* nothing here freezes or becomes load-bearing. This is the counting half of
[symmetry breaking](./philosophy/dynamics/symmetry-breaking.md), without the path-dependence.

## The step to AI
In high dimensions nearly every pair of random directions is close to perpendicular. That gives unrelated
words room to stay apart, and it makes chance alignment rare, so alignment that does appear means something.

**Models do converge, partly.** In Plato's Key, one model's internal vector for France is rotated into another
model's slot for Germany, and "the capital of Germany is" now yields Paris. Across 132 directed pairs from
12 models, the median swap works 40% of the time, against 56.5% when a model is given its own vector and at
most 1.7% for random rotations. Only simple factual recall was tested.

## Converging on what?
Balestriero and LeCun prove, for idealized JEPA models, that representations agree up to rotation when the
models share the same pattern of *which things go together*. When that pattern differs, their bound on the
disagreement grows with the difference. The theorem does not cover next-token training.

So what gets shared is the shape of the data. That may be reality or just the same internet, and agreement
alone can't say which. The prisoners in Plato's cave agree about the shadows too.

## Is it a limit?
The video says yes: a trillion rods teach nothing a million didn't, so AI may plateau.

**Chris: probably wrong.** The limit was proposed earlier this year, and we seem to be breaking out of it.
Similar data gives converging models; learning to expand the data gives different perspectives.

- **For him:** the rods plateau because the *shape* never changes. More tosses sharpen one answer; a disc gives
  a new one. What training asks also matters: in the JEPA paper, pairing two descriptions of the same scene
  matched next-token training's image-text alignment with about 42 times fewer samples.
- **Neither source claims a plateau,** in what was read of them. It is the host's inference.
- **Against:** expanding the data may work the other way. If every model ends up covering the *whole* world,
  they should converge more, not less. Different slices diverge; complete coverage may not.
- **Not settled here:** one quick search found commentary on progress past the data wall, not measurements.

## What it costs: agreement is weaker evidence
If models share a shape, a second model is not a fully independent check. This has been measured. Across more
than 350 LLMs, two models that were both wrong gave the same wrong answer 60% of the time on one leaderboard,
and larger, more accurate models had highly correlated errors even across architectures and providers. In a second study, ten LLM judges carried about as much information as 3.5 independent ones.

That bears on the [second-model critic](./karpathy-three-layer-method.md), and matches the two readers who
[agreed on the same wrong answer](./repairing-llm-code.md). It is Chris's expansion point from the other side:
**to get an independent check, change the shape, not the count.** Bytecode, a compiler or real dice qualify
because they were not learned from the same text.

## Open Questions
- Does broader training data make models diverge, or converge faster? Chris's point and the "Against" above predict opposite results.
- How much is a second model's agreement worth on *our* tasks? The ten-judges-worth-3.5 figure is for LLM judging, not code or research review.
- Is there a model pair different enough in data to count as an independent oracle?

## Tags
[ai](../tags/ai.md), [machine-learning](../tags/machine-learning.md), [grounding](../tags/grounding.md), [epistemology](../tags/epistemology.md), [mathematics](../tags/mathematics.md), [philosophy](../tags/philosophy.md)
