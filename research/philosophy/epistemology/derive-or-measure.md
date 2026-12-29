---
status: active
created: 2026-12-07
published: true
layout: layouts/page.njk
title: "Derive or Measure — When the Test Can't See the Effect"
---
# Derive or Measure
> The math gives the size of an effect under a model; the test tells you whether the model is complete. Most method errors are asking one instrument to do the other's job: testing what should be derived because it sits inside the noise, or trusting a derivation the results keep contradicting.

**Links:** [NA1 project — why, findings, lessons](../../../projects/game-annotation/nes/na1/README.md), [Reading Outcome Statistics](./reading-outcome-statistics.md) (single-number failures; this page is the *method* one level up), [The Weighting Problem](./weighting-problem.md), [LLMs as Praxeological Actors](../../economics/llm-praxeology.md), [Weinstein x Murphy — Gauge Theory Applied to Economics](../../debates/weinstein-murphy-gauge-theory-economics.md), [Karpathy Three-Layer Method](../../karpathy-three-layer-method.md), [Epistemology](./README.md)

**Specimen source:** the NA1 strategy-sim work, [`na1-decompiler`](https://github.com/chrisaacson69/na1-decompiler) (`docs/appendix-formulas.md`, `docs/synthesis-frontier.md`), and the session logs [NA1 #132: measuring one decision](../../../logs/2026-12-04-na1-measurement.md), [NA1 #133: training and the Give calculated](../../../logs/2026-12-07-na1-training-gifts.md), and [NA1 #134: the stalls are churn](../../../logs/2026-12-08-na1-stall-churn.md). Chris (2026-12-07): *we are too quick to go to the "let's test it" mentality; the economic gains we are finding are real, but there are other factors that mean these gains are not impacting wins.*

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

**Played (NA1 #133, 2026-12-07).**
- **Three Gives, not two.** The harvest marks reset at the start of Summer, so a Fall, a Winter and a Spring Give all pay the next Fall. Each Give raises both stats, and the harvest values them as wealth + 0.4 loyalty.
- **Equal pieces.** The concave gain makes equal pieces best: Fall ⅓, Winter ½ of the rest, Spring all. (6 − skill) cancels out of the split. The stat's rise between Gives moves the optimum only to about 37/54%, worth 0.8%.
- **The cap binds.** The gain wanted is (cap − stat)/2, so the amount that fills it has a closed form, and more buys nothing. From year 10, a quarter of the budget would buy nothing.
- **One race, as a check.** Built as one rule and raced once to check it, not to search: +28 of 1,920 (z +2.30) and +9 of 960 on a holdout (z +1.32). Adopted.
- **Close to a free change.** The slot it consumes was mostly the fallback Train, which the same entry found worth less than a gift in that slot. So in §6's terms the split was close to a free change.

The derivation also has limits the formula alone can't settle. These are listed under Open Questions.

## 5. Real gains that don't reach wins

The economic gains are real at their own level and still don't show in win rate, because win rate is the **last link of a chain**. Each link loses signal along the way:

economic gain → income (filtered by the Summer re-seeded marks; loyalty enters at 40% before tax, so half the ROI) → men and tempo → battles (the bribe, plague, the dice) → the game (old age, which faction the AI picks to attack).

- **Measure each link where its signal is largest.** Measure a Give by its loyalty and harvest, not by wins. The #121 hire fork shows the pattern: harvest 5-9% behind for 8 years and fewer men from the second year, all clear at the level of the economy, while the game-level total was −1.9 points at z −2.3.
- **Compute the chain, and test it once.** If every link is derived, the win effect is their product. Then one race checks whether the chain is complete.
- **Calibrate the derivation before trusting its gain** ([NA1 #135](../../../logs/2026-12-08-na1-stall-churn.md)). A calculated boom-then-hire plan promised the first conquest 2-2.75 years sooner. Each constraint added cut into that gain: upkeep, gold and rice kept apart, the rice shield and capital line the attack rule demands, the measured drift of the line, and the Summer rice. Calibrated, the forecast predicted the strike without bias at every horizon (half within ±3 seasons). Its optimum then fell 1-3 seasons ahead of what the existing rule already did, inside the noise. Measuring each link's prediction error by horizon is what told a real gain from model optimism, and it took no race.
- **A gain that does not convert means the bottleneck is elsewhere.** #132's bribe-aware rule was right about the battle and wrong about **tempo** (Chris: *we are fighting time*). The economy may simply not be the binding constraint on the boards being lost.

## 6. Bundle the gains, price the costs

Chris: *minor is still real; 1% here plus 1% there adds up.* It does, and it adds faster than the noise. From #132's own race (−17 of 1,920 at z −1.36), one standard error is about 12.5 games, or 0.65 points, so a single race needs about 1.3 points to show. One +1% change is z≈1.5, invisible. Three bundled are +3% against the same noise, z≈4.6. Testing them one at a time costs k races that cannot resolve anything; testing the bundle costs one race that can.

This breaks the rule of changing one variable at a time, and that is deliberate. Fisher's case for factorial design was that one-at-a-time is the *less* efficient method, and it cannot see interactions at all.

- **Interactions follow from the mechanism.** Two changes interact only if they compete for the same scarce input: the fief's command slot, the same gold, the Summer window, tempo. Draw that map from the formulas and test only the pairs that share an input. If a bundle disappoints, run it once without each piece (k + 1 races, not 2^k).
- **Free changes vs. priced changes.** A change is mechanism-positive only *net of what it consumes*. A **free** change consumes nothing another action wants (zeroing the reserves). Adopt it on mechanism with a *not worse* check. A **priced** change consumes a slot or tempo. The split Give spends a second command before the same harvest, so it is two gives of a/2 against one give of a **plus the best other use of that slot**. The split bonus has to beat that use.
- **Test the prices, derive the choices.** The missing number is a **shadow price**: what one more command slot, or one season of tempo, is worth in a given state. Prices are few and choices are combinatorial, so spend the races there: fork *a free extra action vs. none* (`rulefork` already plays one decision both ways). Then every micro-decision is arithmetic: formula gain minus the priced cost of what it consumes. This is the Austrian answer turned into method: prices carry the information so that no one has to test every trade.
- **The bundle race checks the model, not the pieces.** Run it on a holdout set and compare it to the predicted sum. If it matches, keep deriving. If it falls short, a price is wrong or an interaction is missing, and a fork finds which.

## 7. Why mechanism-positive changes keep measuring negative

Chris: *in theory these should be gains, but empirically they usually have losses; even zeroing the reserves came out negative, and there seems to be no mechanism why.* There is a candidate mechanism, and it is in the benchmark rather than the game:

- **The incumbent is selected on these seeds.** The baseline is what survived many races on the same 1,920 games. Each adoption kept whichever arm scored best, so part of the baseline's score is luck on these particular seeds.
- **Any change re-rolls the games.** One more gold spent changed 1,808 of the 1,920 games (#132). A truly neutral change therefore gives up the incumbent's luck and regresses toward its true value. On a reused benchmark, **neutral changes are expected to measure slightly negative**, and small real gains get cancelled out.
- **Co-adaptation is the second candidate.** Rules tuned with the old behaviour present (a threshold that silently assumed the 1-gold buffer) can lose a little when it goes, even if the ROM says the buffer was useless.

This makes a sharp prediction, which is what §8 asks of a repair. **On a fresh holdout seed set, the losses of mechanism-positive changes should shrink toward zero or flip sign.** If they persist on fresh seeds, the benchmark is cleared and the missing variable is in the game (co-adaptation, tempo, an opportunity cost the formula left out). Either outcome is a finding.

## 8. When the math says X and the results keep saying Y

That is the signal that the model is missing something, but only if:
1. **It beats the noise in aggregate**, even if no single test does. Keep a ledger: 8 of 10 small negatives has about a 5% chance by luck (56/1,024), though the arms are not fully independent.
2. **It points to a missing variable, not to more volume.** Find it with a fork, not a bigger sample.
3. **The repair predicts something new** (Lakatos: progressive vs. degenerating). A patch that only explains away the miss is an epicycle.

**A measured input can go stale** ([NA1 #134](../../../logs/2026-12-08-na1-stall-churn.md)). The planner priced a conquered fief left under threat as kept a year 76% / 57% of the time. That table was measured on an older player. The current player's own games say 31% / 37%, and the stalls were churn on exactly those prizes. Re-measured, the table gained on both seed sets. A measured price is conditional on the policy that generated the data, like the Phillips curve in §9. So re-measure each generation. Before pricing a hazard, net out the background: a border fief that launches nothing is still lost within a year about 2-3% of the time.

## 9. Both schools fail at the same joint

- **Praxeology** is like the ROM: its deductive core follows from its definitions, so data cannot refute it. Applying it requires extra assumptions about real behaviour, and those are empirical. The fair criticism is not *"they deduce"*; it is the refusal to let a persistent miss count against those extra assumptions. Post-2008 forecasts that QE would produce high consumer-price inflation are the usual case. *"It went into asset prices"* is a repair if it predicts something new, and an epicycle if it does not.
- **Mainstream empirics** has the mirror-image failure: regressions with no model behind them, forking paths, and nulls reported as *no effect*. The **Lucas critique** is the classic case where theory beat data: the Phillips curve was a real regularity and broke once policy leaned on it, because it left out expectations.

Neither owns the error. Each fails when one instrument is allowed to overrule the other outside its range.

## The rule, in order

1. Derive from the lowest ground truth you have.
2. Compare the expected effect to the minimum detectable effect. If it is smaller, the test only checks *not worse*.
3. Pair and fork before adding samples.
4. Test the model's large, sharp predictions, not each small conclusion.
5. Measure each link at its own level, and compute the chain to the outcome.
6. Bundle free, mechanism-positive changes; price the ones that consume a slot or tempo; spend races on the prices, not the choices.
7. Judge every change on seeds the incumbent was not selected on.
8. Keep a ledger of discrepancies. Same-signed nulls are evidence.
9. When a discrepancy is real, look for the missing variable, and accept only repairs that predict something new.

## Open Questions

- ~~The Give split as played is two gives before the same harvest (Chris, 2026-12-07). Per the appendix, both must land before the Summer banner's snapshot to pay the same Fall. Does loyalty cap, and does the shared amount's wealth gain shift the optimum?~~ **Resolved 2026-12-07** → [§4, Played](#4-derive-the-optimum-and-how-flat-it-is-the-give-split): up to three Gives before the reset, equal pieces (about 37/54% with the stat's rise, worth 0.8%); the cap binds from year 10.
- What is one command slot worth, and one season of tempo, by season and position? Measured by a fork, these shadow prices would let the priced changes be derived instead of raced. *Partial (2026-12-07, NA1 #133):* in the fallback Train's slot, a gift was worth more (+68 of 1,920; holdout +52 of 960). *Partial (2026-12-15, [NA1 #158](https://github.com/chrisaacson69/na1-decompiler/blob/main/docs/synthesis-frontier.md)):* tempo's price by position is the value table's slope in age, P(win | age, harvest share). A year costs about 1 point of win chance when we are ahead and young, and 5-9 points on the clock's front (age 45 at 30-40% of the harvest, up to 60 at 60-80%). It was measured, not forked. Pricing a wasted attack's delay with it matched what happened (0.030 against 0.028 ± 0.005). *Correction (2026-12-15, NA1 #159):* the fork disagreed. Racing a planner that acted on that price, game for game, put a waste at one fief at about 9 seasons, not the 16 measured. Comparing outcomes across positions counted the slow positions where wastes happen as the waste's own cost, and the in-cell check shared that confound. A rule that acts where its estimate is highest also selects that estimate's errors: priced 0.49, came 0.21. A measured price is a hypothesis until a fork confirms it.
- Do the slight losses of mechanism-positive changes (#132's reserves, 8 of the last 10 arms) disappear on a holdout seed set? If yes, the incumbent's selection luck is the mechanism; if no, the missing variable is in the game. *Partial (2026-12-07, NA1 #133):* the holdout now exists (seeds 8000-8019). #132's preset scored 81.1% there against 83.0% on the benchmark (z about 1.2, unpaired), and both #133 gains held. The reserves have not been rerun there yet.
- Which link of the economy → win chain is the binding constraint on the boards NA1 still loses? Measuring that may say whether further economic tuning can move wins at all. *Partial (2026-12-08, [NA1 #134](../../../logs/2026-12-08-na1-stall-churn.md)):* in the old-age stalls, it is holding conquered fiefs. The header cap rarely binds, and men are hired and reach the front. They are spent on prizes that are retaken within a season. *Partial (2026-12-15, [NA1 #157](https://github.com/chrisaacson69/na1-decompiler/blob/main/docs/synthesis-frontier.md)):* 94% of the retaken prizes were left short of some neighbour's attack line at the battle. Prizes that met it were kept 97.7% of the time. The shortfalls come from the defender's own fiefs being left out of the line, from footholds' low keep, and from variance.
- Can the minimum detectable effect of the 1,920-game race be stated as a standing number, so every proposed tweak is first checked against it?

## Tags
[epistemology](../../../tags/epistemology.md), [methodology](../../../tags/methodology.md), [mathematics](../../../tags/mathematics.md), [economics](../../../tags/economics.md), [nobunagas-ambition](../../../tags/nobunagas-ambition.md), [simulation](../../../tags/simulation.md)
