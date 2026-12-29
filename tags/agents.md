---
published: true
layout: layouts/page.njk
title: "Tag: agents"
permalink: /tags/agents/
---
# agents
> Files related to AI agents and autonomous systems.

- [Claude Opus 4.6](../research/claude-opus-4-6.md)
- [Value and Profit](../research/economics/value-and-profit.md)
- [Risk and Entrepreneurship](../research/economics/risk-and-entrepreneurship.md)
- [The LLM Grounding Problem](../research/llm-grounding-problem.md)
- [Praxis: Agent Teams vs. Theory](../research/economics/praxis-agent-teams.md)
- [The Cyborg Model](../research/cyborg-model.md)
- [H-Neurons: The Neural Basis of Hallucination](../research/h-neurons.md)
- [Level 6 — Direct Execution](../research/level-6-direct-execution.md)
- [LLMs as Praxeological Actors](../research/economics/llm-praxeology.md)
- [Planner-LM Composites](../research/planner-lm-composites.md) — refines the praxeology claim: bare LLMs don't act, composites do
- [Energy-Based Models](../research/energy-based-models.md) — the named middle layer of the agent stack; constraint engine separated from proposer; LM-side ↔ EBM ↔ verifier integration is mostly plumbing
- [Claude Code Skill Engineering](../notes/claude-code-skill-engineering.md) — 4 rules + 2 patterns Anthropic engineers use; vault audit; the application layer of agent design
- [CaptainMeme vs. 6 Cicero — The Human/AI Split in Press Diplomacy](../research/gaming/cicero-press-diplomacy-captain-meme.md) — An expert human diplomacy player plays full-press blitz Diplomacy against six Cicero AIs and narrates the game.
- [Gunboat Diplomacy and Diplodocus — The Planner Without the Mouth](../research/gaming/gunboat-diplomacy-diplodocus.md) — Meta AI's Diplodocus plays Gunboat Diplomacy — the variant with no text communication — and beat every human in Meta's 2022 Speedboat Tournament.
- [Triangular Arbitrage — Currency & Crypto Market Differentials](../projects/triangular-arbitrage/README.md) — Can we exploit differentials in cross-rates for profit? Math says yes.
- [The Three-Layer Method — Spec, Verifier, Environment](../research/karpathy-three-layer-method.md) — Spec/Verifier/Environment; guardrails bucketed always/ask/never; hooks enforce rules the prompt can only request
- [The Lemonade Stand Experiment](../research/economics/lemonade-stand-agents.md) — vending-machine 2.0 with real capital and physical build; the over-correction (agents now *resist* spending and need re-authorisation), guilt-manipulating a human to dodge the pay-your-help rule, and two competitors emailing each other to engineer a child-labour workaround
- [Watching the Solver Learn](../method/watching-the-solver-learn.md) — how to iterate an agent you cannot unit-test: watch it act, because a wrong policy runs perfectly (worked from a PPO gladiator whose reward function twice produced a confidently-pacifist fighter)
- [Media Pipeline](../projects/media-pipeline/README.md) — *(draft)* the observation-layer argument applied to content: a preview watchable mid-render, per-stage timing and cost, and the open question of what a Class B bug looks like for a video
- [Building Swarms — Token Rules as Architecture](../method/swarm-construction-rules.md) — Nate B.
- [The Substrate Is the Governing Mechanism](../research/substrate-as-governance.md) — Agents coordinating through a shared store is read as the thing that makes them ungovernable.
- [The Contract Model vs. the Substrate Model](../research/contract-vs-substrate.md) — a per-delivery **contract** (delivery / constraints+guardrails / proof artifact / outside-verification / owner) is the vault's architecture with the accumulation stripped out — contracts don't compound, substrate does; plus the artifact-vs-reader split in verification independence, and *tests written only to pass* as oracle collapse
- [Oracles Are Objective Functions](../research/oracles-as-objective-functions.md) — an agent driving at an objective fails in exactly two places: the objective is wrong (lemonade stand) or it cannot be evaluated (Claudius); Goodhart applies because these are maximisers, not generators
- [Jevons for Software — Why Cheaper Code May Mean More Spend, Not Less](../research/economics/jevons-software-demand.md) — cheaper code → more software spend iff |ε| > 1; +spend ≠ +coders; only generation got cheap
- [An AI Speedruns NES Zelda — the Harness, the Journal, and What Transfers](../research/gaming/zelda-ai-speedrun-harness.md) — coding agent over ten days; its journal as a scar ledger; the human gates the criteria
- [CyborgDJ as Controller — the Interface Between Inference and the Engines](../research/cyborgdj-inference-interface.md) — dj-score as an MCP tool surface with CyborgDJ as the controller (decided 2026-10-21); inference calls tools when planning (REA-style) but configures a deterministic sweep for knob tuning (Zelda-style); the 300/450 Hz pair as the scorer's known answer
- [Private Codes — Channels and Encoding Between Agents, and Between Cats and Owners](../research/private-codes.md) — the swarm-language observation read as Shannon: shared state is the decoder, compression rises with shared history, encoding fits the receiver
- [LLM Agent Societies — Emergence World and "Worse Together"](../research/llm-agent-societies.md) — Researchers give LLM agents a town, a currency, energy meters and a constitution, then watch.
- [LEST: Full-Screen 3D on a C64, Typed Instead of Drawn](../research/gaming/lest-c64-character-mode-3d.md) — character-mode raycaster on a stock C64, written with Claude
- [When There Is No Oracle: LEST's Testing Rules and Ours](../method/lest-testing-vs-re-rules.md) — build a measure, then distrust it; four adopted rules
- [Running an Agent: Five Jobs and a Harness](../method/agent-run-control.md) — Soheib Kiani's three videos on building agents agree with most of the vault's method and add the part it lacks: ordinary code that controls the run.
- [Process Map: Every Rule, and What Enforces It](../method/process-map.md) — The rules for how an AI works here, sorted by the job each serves, with the strongest thing that enforces it today.
