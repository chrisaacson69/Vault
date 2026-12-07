---
status: active
created: 2026-12-07
published: true
layout: layouts/page.njk
title: "Derive or Measure — When the Test Can't See the Effect"
---
# Derive or Measure
> The math gives the size of an effect under a model; the test tells you whether the model is complete. Most method errors are asking one instrument to do the other's job: testing what should be derived because it sits inside the noise, or trusting a derivation the results keep contradicting.

**Links:** [Reading Outcome Statistics](./reading-outcome-statistics.md) (single-number failures; this page is the *method* one level up), [The Weighting Problem](./weighting-problem.md), [LLMs as Praxeological Actors](../../economics/llm-praxeology.md), [Weinstein x Murphy — Gauge Theory Applied to Economics](../../debates/weinstein-murphy-gauge-theory-economics.md), [Karpathy Three-Layer Method](../../karpathy-three-layer-method.md), [Epistemology](./README.md)

**Specimen source:** the NA1 strategy-sim work, [`na1-decompiler`](https://github.com/chrisaacson69/na1-decompiler) (`docs/appendix-formulas.md`, `docs/synthesis-frontier.md`), and the session log [NA1 #132: measuring one decision](../../../logs/2026-12-04-na1-measurement.md). Chris (2026-12-07): *we are too quick to go to the "let's test it" mentality; the economic gains we are finding are real, but there are other factors that mean these gains are not impacting wins.*

## 1. "No effect" usually means "inside the margin of error"

A test can only resolve effects larger than its **minimum detectable effect**, which noise and sample size set before you run it. Below that line, a null result is *can't tell*, not *zero*. Reporting it as "no effect" is the common mainstream failure, in policy papers and in our own races alike.

Two further ways a real effect reads as zero:
- **Cancelling effects.** NA1 #41, #40's upkeep rule run on all 17 boards: the mean did not move (66.3% → 66.6%), but split by whether the game was attacked, it saved 97 games and lost 6 in attacked games, and saved 3 and lost 72 in the others. Two large effects of opposite sign summed to nothing.
- **A metric too far downstream.** See §5.

**Repair:** before testing, estimate the effect against the minimum detectable effect. If it is smaller, the test cannot be the judge. Use it only as a check that the change is not worse.

## 2. The burden of proof depends on what grounds the claim

| Grounded by | Must pass | Example |
|---|---|---|
| **Mechanism** (ROM formula, identity, deduction) | *Not shown worse* | #132 reserves: z −1.36, adopted because the ROM says the held gold and rice are useless |
| **The test alone** | Beat a **holdout** set | #132: 8 of the last 10 adopted arms came out slightly negative later, the winner's curse of a reused benchmark |

In Bayesian terms, a mechanism is a strong prior and a noisy test barely moves it. A repeated, same-signed discrepancy should move it (§6).

## 3. Shrink the noise before adding samples

Pair before you scale up: common random numbers, the same dice for both arms, fork one decision both ways (`na1sim.rulefork`), find where the two runs part (`na1sim.diverge`). When pairing stops helping, what is left is a finding: quieting the dice cut discordance only from 13% to 9%, so most of the noise is the game's own chaos.

## 4. Derive the optimum, and how flat it is: the Give split

Give-Peasants (ROM `$891D`): `gain = 2·⌊5a ÷ √(⌊(output + loyalty)/2⌋ + a)⌋`. The square root in the denominator makes two gives beat one. The tempting empirical move is to try 50/50, see a gain, and stop, or to race a grid of splits. The formula answers it directly. Two gives back to back, with the first gain raising the second's base:

| loyalty / output, total | once | 50/50 | best | best first share |
|---|---|---|---|---|
| 40 / 100, 100 | 76 | 90 | 90 | 27-73% (a plateau) |
| 40 / 100, 200 | 124 | 146 | 154 | 48% |
| 20 / 60, 60 | 60 | 68 | 72 | 33-66% |
| 80 / 200, 100 | 66 | 72 | 74 | 27-55% |
| 40 / 100, 40 | 40 | 42 | 44 | 67-72% |

(computed from the exact integer formula, every split tried; script kept in the session scratchpad, not committed)

Two lessons follow, and no race could have given either:
- **Splitting is worth 10-20%; tuning the split is worth 0-5%.** Near an optimum, a first-order error costs only second-order loss (the envelope theorem), so the curve is flat. Integer flooring turns the top into a **plateau**, where many splits tie exactly.
- **A test could never find 35/65 against 50/50.** The difference is a few points of loyalty, far below what a game-level race can resolve. The derivation also tells you the question barely matters, which is itself the answer.

The derivation also has limits the formula alone can't settle. These are listed under Open Questions.

## 5. Real gains that don't reach wins

The economic gains are real at their own level and still don't show in win rate, because win rate is the **last link of a chain**. Each link loses signal along the way:

economic gain → income (filtered by the Summer re-seeded marks; loyalty enters at 40% before tax, so half the ROI) → men and tempo → battles (the bribe, plague, the dice) → the game (old age, which faction the AI picks to attack).

- **Measure each link where its signal is largest.** Measure a Give by its loyalty and harvest, not by wins. The #121 hire fork shows the pattern: harvest 5-9% behind for 8 years and fewer men from the second year, all clear at the level of the economy, while the game-level total was −1.9 points at z −2.3.
- **Compute the chain, and test it once.** If every link is derived, the win effect is their product. Then one race checks whether the chain is complete.
- **A gain that does not convert means the bottleneck is elsewhere.** #132's bribe-aware rule was right about the battle and wrong about **tempo** (Chris: *we are fighting time*). The economy may simply not be the binding constraint on the boards being lost.

## 6. When the math says X and the results keep saying Y

That is the signal that the model is missing something, but only if:
1. **It beats the noise in aggregate**, even if no single test does. Keep a ledger: 8 of 10 small negatives has about a 5% chance by luck (56/1,024), though the arms are not fully independent.
2. **It points to a missing variable, not to more volume.** Find it with a fork, not a bigger sample.
3. **The repair predicts something new** (Lakatos: progressive vs. degenerating). A patch that only explains away the miss is an epicycle.

## 7. Both schools fail at the same joint

- **Praxeology** is like the ROM: its deductive core follows from its definitions, so data cannot refute it. Applying it requires extra assumptions about real behaviour, and those are empirical. The fair criticism is not *"they deduce"*; it is the refusal to let a persistent miss count against those extra assumptions. Post-2008 forecasts that QE would produce high consumer-price inflation are the usual case. *"It went into asset prices"* is a repair if it predicts something new, and an epicycle if it does not.
- **Mainstream empirics** has the mirror-image failure: regressions with no model behind them, forking paths, and nulls reported as *no effect*. The **Lucas critique** is the classic case where theory beat data: the Phillips curve was a real regularity and broke once policy leaned on it, because it left out expectations.

Neither owns the error. Each fails when one instrument is allowed to overrule the other outside its range.

## The rule, in order

1. Derive from the lowest ground truth you have.
2. Compare the expected effect to the minimum detectable effect. If it is smaller, the test only checks *not worse*.
3. Pair and fork before adding samples.
4. Test the model's large, sharp predictions, not each small conclusion.
5. Measure each link at its own level, and compute the chain to the outcome.
6. Keep a ledger of discrepancies. Same-signed nulls are evidence.
7. When a discrepancy is real, look for the missing variable, and accept only repairs that predict something new.

## Open Questions

- The Give split as played: can one fief give twice in a season, or are the two gives in different seasons? If they span the Summer re-seed, the marks (a Spring gift pays this Fall, a Summer gift pays next Fall) change the objective. Does loyalty cap, and does the shared amount's wealth gain shift the optimum?
- Which link of the economy → win chain is the binding constraint on the boards NA1 still loses? Measuring that may say whether further economic tuning can move wins at all.
- Can the minimum detectable effect of the 1,920-game race be stated as a standing number, so every proposed tweak is first checked against it?

## Tags
[epistemology](../../../tags/epistemology.md), [methodology](../../../tags/methodology.md), [mathematics](../../../tags/mathematics.md), [economics](../../../tags/economics.md), [nobunagas-ambition](../../../tags/nobunagas-ambition.md), [simulation](../../../tags/simulation.md)
