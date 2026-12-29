---
status: active
created: 2026-02
published: true
layout: layouts/page.njk
title: "Monopoly"
permalink: /projects/monopoly/
---
# Monopoly
> Monopoly game engine with mathematically rigorous AI — Markov chains, property valuation, and strategic trading.

**Repo:** [github.com/chrisaacson69/monopoly](https://github.com/chrisaacson69/monopoly)

## Vault ↔ Project Relationship

The Vault's gaming research pages contain the **abstract theory**. The Monopoly repo contains the **applied implementation**. Findings from the project validate or challenge the theory, which feeds back into the Vault.

| Vault (theory — research/gaming/monopoly/) | Monopoly Repo (applied) | Status |
|---|---|---|
| [Nash Bargaining Problem](../../research/gaming/nash-bargaining-problem.md) | `research/positional-value-analysis.md` — 3-player Orange coalition, Shapley value | Vault has abstract theory; repo has Monopoly-specific worked example |
| [Multiplayer Coalition Problem](../../research/gaming/multiplayer-coalition-problem.md) | `research/positional-value-analysis.md` — coalition formation dynamics | Vault has abstract theory; repo applies to Orange split |
| [Bilateral Trade Valuation](../../research/gaming/bilateral-trade-valuation.md) | `research/valuation-notes.md` — denial value, time-to-impact, knockout probability | Vault has trajectory framework; repo adds concepts (now captured in [Frontier Trade Theory](../../research/gaming/monopoly/frontier-trade-theory.md)) |
| [Subgraph Investment Optimization](../../research/gaming/monopoly/subgraph-investment-optimization.md) | `ai/property-valuator.js` — EPT and ROI calculations | Vault has abstract framework; repo has implementation |
| [Frontier Trade Theory](../../research/gaming/monopoly/frontier-trade-theory.md) | `research/simulation/GROWTH-AI-SUMMARY.md` — tournament results | Theory in vault; empirical validation in repo (results summarized in frontier page) |
| [Subgraph Trade Engine Spec](../../research/gaming/monopoly/subgraph-trade-engine-spec.md) | `research/simulation/subgraph-*.js` — implementation of the spec | Spec in vault; code in repo |
| [Praxis: Agent Teams](../../research/economics/praxis-agent-teams.md) | `research/SESSION_SUMMARY.md` — Markov engine, technical architecture | Vault has economic framework; repo has Monopoly application |

**The rule:** All theory lives in the Vault (`research/gaming/monopoly/`). Implementation lives in the repo. Cross-link, don't duplicate. Repo research files (`positional-value-analysis.md`, `valuation-notes.md`) are earlier working notes now superseded by the vault's theory pages.

## Overview

Full Monopoly implementation in JavaScript with a deep AI stack. The engine models the complete game (properties, auctions, trades, jail, chance/community chest) and the AI uses Markov-chain positional analysis to compute Earnings Per Turn (EPT) for every property, driving trade evaluation and strategic decisions.

### AI Architecture

- **Markov Engine** — steady-state landing probabilities for all 40 tiles
- **Property Valuator** — EPT based on landing probability × rent, accounting for monopoly/house multipliers
- **Monte Carlo Validation** — empirical verification of Markov predictions
- **Strategic Trade AI** — trade filtering based on empirical monopoly win rates
- **20+ AI variants** in `simulation/` for comparative testing

### Key Results

- Best AI (StrategicTradeAI) achieves 35.7% win rate in multi-player games
- Trade quality filtering based on empirical monopoly win-rate data
- Genetic algorithm optimization explored for parameter tuning

## Lessons from the Monopyly port (February 2026)

The AI was ported to [Monopyly](https://github.com/chrisaacson69/monopyly), a Python tournament with sealed-bid deals.
It won about 28% there (18th of 42); the top simple AIs won about 44%. Moved here from session notes on 2026-12-29.

- **The right ranking beat precise pricing.** The best simple AI hardcoded which color groups are worth having, and its
  order matched ours once we computed return on full cost: Orange, Red, Dark Blue, Yellow, Green, Purple, Light Blue,
  Brown. Our earlier hand-tuned order had Green above Orange.
- **Sealed bids erase a pricing edge.** Both sides set limits blind and meet in the middle.
- **Refusing beats settling.** The top AIs would rather not trade than accept a below-median monopoly.
- **A growth model values lone properties at zero.** Ours gave them away until they got a mortgage and blocking value.
- **Trade toward a set, not only to complete one.** Such 1-for-1 swaps raised focused-test wins from 27% to 32%.

**Test results from the main engine** (one new AI against three old, so 25% is even):

| Change | Wins | Z |
|---|---|---|
| Simulate both players growing at once, with rent between them | 33.1% | 10.25 |
| Mortgage single properties to fund houses | 31.1% | 7.76 |
| Bid from the growth model, auction-only games | 42.3% | 17.87 |
| Same bidding, normal games | 26.6% | 1.65 (marginal) |
| Leave jail only while property is unowned | 25.9% | 1.14 (no clear effect) |

**Not tried:** counter-offers, and waiting to trade until every property is sold, as the best simple AI does.

## Tags
[gaming](../../tags/games.md), [projects](../../tags/projects.md), [economics](../../tags/economics.md), [game-ai](../../tags/game-ai.md), [javascript](../../tags/javascript.md)
