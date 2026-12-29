---
status: active — thesis
created: 2026-12-09
published: true
layout: layouts/page.njk
title: "Act, Commit, Price, Constrain — How Scopes Divide the Work of Planning"
---
# Act, Commit, Price, Constrain — How Scopes Divide the Work of Planning
> You must act in the present but plan for the future, and the two seem to pull against each other. They stop conflicting once each **scope** does its own job. The action slot **acts**. The period in which information renews **commits**. The forecastable horizon **prices**. The end of the game **constrains**. MIRR is the bridge: it turns the long scope into a number the short scope can act on. Getting better improves each scope and never merges them. Some of the future doesn't exist yet, and some of it reacts to you.

**Links:** [NA1 project — why, findings, lessons](../../../projects/game-annotation/nes/na1/README.md), [Convergence Is a Process](../../../notes/convergence-as-process.md), [Scope Confusion](../morality/scope-confusion.md), [MIRR — 4X Strategy as Capital Allocation](../../gaming/mirr-4x-framework.md), [The Margin Sets the Intelligence](../../gaming/margin-sets-player-intelligence.md), [NA1 Turn Economy](../../gaming/na1-turn-economy.md), [Variance Is Not Luck](../../economics/variance-is-not-luck.md), [Risk and Entrepreneurship](../../economics/risk-and-entrepreneurship.md), [Newcomb's Paradox](./newcombs-paradox.md), [Structure vs Adaptability](../../../notes/structure-vs-adaptability.md), [The Phase-Agnostic Engine](../../gaming/phase-agnostic-evaluation.md) (a chess engine keeps the scopes and merges only the currency)

## The problem

Chris's version (2026-12-09): an NA1 player gets **one command a season**. Nothing happens unless it can be broken into individual turns. But the harvest comes once a year, so spending is naturally planned a year at a time. The planner goes further: it may be pricing an attack nine or more years out. *"You try to plan 9 years out, and the target moves... it can even move 1 year out or even turn to turn."* So you have to plan at the large scope and live at the immediate one, and the two can make conflicting demands.

It's the same tension as the [short-happy vs long-dull life](../../../notes/convergence-as-process.md#the-opening-problem). People asked usually pick short and happy, until Chris makes the happy part *very* short. That shows they aren't maximizing one axis at one scope. The long scope puts a **floor** under the short one.

## The four jobs

| Scope | NA1 clock | Job | What it produces |
|---|---|---|---|
| **Action** | season (one command) | **act** | the irreversible step |
| **Information** | fiscal year (harvest) | **commit** | the buy, made once the new information is in |
| **Campaign** | multi-year | **price** | an unbiased forecast, folded into MIRR |
| **Life** | the lord's age, the game clock | **constrain** | a deadline or floor: a limit, not a goal |

**The rule:** commit no further out than your information renews, and price as far out as you can forecast without bias. The conflict between scopes is real only when one scope does another's job:

- **Committing at the long scope** gives the receding target: a locked-in plan the world has moved away from.
- **Pricing at the short scope** gives greedy play that never sees the deadline. That's fine with a big margin and fatal with a thin one.
- **Ignoring the constraint scope** optimizes speed over survival. Chris's NA1 metric is *"% win, not the fastest win,"* which picks the plateau over the edge of the cliff.

## The evidence: NA1, measured

From [`na1-decompiler` synthesis-frontier](https://github.com/chrisaacson69/na1-decompiler/blob/main/docs/synthesis-frontier.md), by session number:

- **Act: the turn is the scarce resource (#71-#86).** Assigning men ahead, feeding rice ahead, and a high morale guard all lost, because each displaced a hire. *A command is only free if it does not cost the turn.*
- **Commit: fiscal-year buys (#142).** Chris: *"buying decisions are usually fiscal-year choices."* Spending gold before the harvest clamps it won games two years sooner (#71-#86).
- **Price: unbiased but wide (#135).** The calibrated forecast predicts the strike without bias at every horizon, but only half its predictions land within ±3 seasons. A forecast like that is good for **pricing** and bad for **committing**. And an explicit "boom for years, then switch" plan added nothing, because *MIRR was already timing the turnover.*
- **Constrain: the lord's life is the deadline (#137).** Wins take 28-40 years, and lords who start at 38-41 win 7-24%. Missing about year 12 for the first conquest halves the win rate (#61).
- **More horizon is not more skill (#60).** A planner looking four conquests ahead tied the greedy player. *"The wall is tempo, not horizon."*

## Why the target moves: two kinds of drift

1. **The plan's assumptions go stale.** In #142 the plan sat in army mode for six Falls *"while its predicted strike recedes a year each year."* Our men fell behind from the second Fall, partly because the price of men rises about 7% a year. A stored "kept a year" price of 76%/57% re-measured at **31%/37%** on the current player (#134). This drift is systematic, and you fix it by **re-measuring**, not by planning further ahead.
2. **The future isn't fully known, and it reacts.** Harvests, disasters and the yearly price roll can't be known in advance, and rivals grow in answer to you. This drift is irreducible. A better model narrows the spread but never closes it. That's why a planner is expected to pay off only [against opponents that answer back](../../gaming/margin-sets-player-intelligence.md).

**Better within a scope, never rid of it.** Every NA1 improvement so far has made a scope sharper: tighter prices, better-timed commits, fewer wasted turns. None has merged two scopes into one plan running from now to the end, and none can, for the reasons above. The scopes are a fixed feature of acting under uncertainty, not a gap in the tools. Chris: *"these are just being better at that scope, not eliminating it."*

## MIRR as the bridge between scopes

[MIRR](../../gaming/mirr-4x-framework.md) takes a stream of future cash flows and returns **one present number**. The long scope reaches today's decision as a **price, not a script**. Each turn the price is recomputed, so the long view informs the decision without binding it. The remaining risk is in the **width** of the cash-flow forecast, not its center: MIRR's reinvestment rate is a point estimate, and the spread grows with the horizon (see [Variance Is Not Luck](../../economics/variance-is-not-luck.md)).

## Where this already appears in the vault

- **[Scope Confusion](../morality/scope-confusion.md)** and the [scale-matching](../../../notes/convergence-as-process.md#scale-matching) section: decide each question at the scale it belongs to. This page applies that to **time** instead of jurisdiction.
- **[Newcomb's Paradox](./newcombs-paradox.md)**, on pre-commitment: a commitment made at the constraint scope (constitutions, vows) is deliberately not re-priced each turn. That is the exception, and it pays only when the commitment itself changes how others act.
- **[The Margin Sets the Intelligence](../../gaming/margin-sets-player-intelligence.md)**: the margin decides how much the longer scopes matter. With a big margin, the action scope alone is nearly enough.

Qui-Gon's version: *"Be mindful of the future, but not at the expense of the moment."*

## Open Questions

- Is the information-renewal period always the right scope for commitment? NA1 has a clean clock (the harvest). Where information arrives continuously (markets, careers), what sets the period?
- Does the four-job split carry over to the life question? The constraint scope there (mortality, health floors) is clear, but there's no MIRR-like price for happiness. Is that missing price the reason people's answers break at the extremes?
- When should a scope be **re-measured** rather than re-planned? #134's stale price suggests re-measuring stored prices on a schedule. What sets the schedule?

## Tags

[philosophy](../../../tags/philosophy.md) · [strategy](../../../tags/strategy.md) · [economics](../../../tags/economics.md) · [nobunagas-ambition](../../../tags/nobunagas-ambition.md) · [game-theory](../../../tags/game-theory.md) · [meta-musing](../../../tags/meta-musing.md)
