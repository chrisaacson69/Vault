---
published: true
layout: layouts/page.njk
title: "Tag: game-ai"
permalink: /tags/game-ai/
---
# game-ai
> Files related to game-playing artificial intelligence.

- [Monopoly](../projects/monopoly/README.md)
- [Slay](../projects/slay/README.md)
- [Slay-C](../projects/slay-c/README.md)
- [Gaming](../research/gaming/README.md)
- [The Multiplayer Coalition Problem](../research/gaming/multiplayer-coalition-problem.md)
- [Slay — Evaluation & Search (the 1v1 case)](../research/gaming/slay-evaluation.md) — eval-term surgery + transposition-first search; cut/join duality, realizable treasury, eval-beats-depth (early-NNUE lesson)
- [The Nash Bargaining Problem](../research/gaming/nash-bargaining-problem.md)
- [Subgraph Investment Optimization](../research/gaming/monopoly/subgraph-investment-optimization.md)
- [Diplomacy: 7 AI Models](../research/gaming/diplomacy-ai-analysis.md)
- [LLM Agents Across Strategic Games](../research/gaming/llm-agents-across-games.md) — seven-game cross-study including Catan (Phase 5)
- [Planner-LM Composites](../research/planner-lm-composites.md) — the agent architecture; Cicero, Monopoly, and the higher praxeology bar
- [LLM Game Benchmark](../research/gaming/llm-game-benchmark.md) — framework for evaluating new LLMs against the seven-game study
- [Gunboat Diplomacy and Diplodocus](../research/gaming/gunboat-diplomacy-diplodocus.md) — planner-only AI wins Gunboat; thesis-confirming case for planner-LM composites
- [CaptainMeme vs. 6 Cicero (Press Diplomacy)](../research/gaming/cicero-press-diplomacy-captain-meme.md) — human/AI split observations; no-grudge signature; N≥3 self-balancing advantage
- [Bilateral Trade Valuation](../research/gaming/bilateral-trade-valuation.md) — A trade's value isn't what you get — it's where both players end up 20 turns later.
- [Capability Without Leverage](../research/gaming/capability-without-leverage.md) — A capability you paid to acquire is worth **zero — or negative — unless something downstream lets it actually shift the outcome.** Face efficiency (EPT-per-dollar, BattleValue,…
- [Efficient Frontier Trade Theory](../research/gaming/monopoly/frontier-trade-theory.md) — Using EPT frontier curves to solve the 3+ player trade valuation problem — reducing the permutation space through structural truths about development velocity and game horizon.
- [Nobunaga's Ambition (NA1) — A Game-Design Crucible](../research/gaming/nobunaga-crucible.md) — Reverse-engineering NA1's bytecode VM down to the actual formulas turned a 1980s strategy game into a **ground-truth source** for game-design theses: claims you can *verify agai…
- [Randomness as the Termination Mechanism for N≥3 Strategy Games](../research/gaming/n3-termination-and-randomization.md) — In a strategy game with **N ≥ 3 players, full attack interaction, and public state**, the deterministic equilibrium is *gang-up-on-the-leader* — coalitions form to suppress whoe…
- [The Hollow Opponent — Where Game Depth Actually Lives](../research/gaming/hollow-opponent-perceived-depth.md) — NA1's AI decoded to argmin-weakest + threshold (one-ply, no dominance frontier); the perceived depth lived in player ignorance and migrated to the board once decoded. The flat-opponent end of the best-response/minimax gradient.
- [The Dead-Verb Test — Mechanism Viability and Whether KOEI Learns](../research/gaming/dead-verbs-mechanism-viability.md) — the AI-tuning side: legitimate *resource* handicaps for weak-era AI vs the design miss of pricing the player's alternative verbs (Bribe/Ninja/Pact/Marry) out of viability; falsifiable per-title "does KOEI learn?" scorecard.
- [Civilization Revolution — The City-Builder That Plays as a Rush](../research/gaming/civ-revolution-wide-rush.md) — the deterministic, hollow AI (~5/~10-turn opening clock; wanders its first unit away from the capital) is the exploit that makes the opening decapitation rush deterministic; the human knows the script while the AI re-rolls blind.
- [Subgraph Trade Engine — Implementation Spec](../research/gaming/monopoly/subgraph-trade-engine-spec.md) — Combining the build frontier with subgraph-driven trade search to create a complete Monopoly decision engine.
- [KOEI AI & combat evolution (5-decompiler study)](../research/gaming/koei-ai-combat-evolution.md)
- [Civilization Revolution — Project Hub](../projects/game-annotation/civ-revolution/README.md)
- [Pluto on the Brood War Ladder — APM Beats Strategy, and Why the Gradient Went There](../research/gaming/pluto-broodwar-apm-over-strategy.md) — An RL-trained Brood War bot (**Pluto**), hacked onto the official Remastered ladder by a third party, reached effective #1 and beat a top-7 Protoss with a build every human heur…
- [An AI Speedruns NES Zelda — the Harness, the Journal, and What Transfers](../research/gaming/zelda-ai-speedrun-harness.md) — an LLM writes the player; savestate search plus lookahead; replay-verified 37:02
- [emu-harness — drive emulators from Python](../projects/game-annotation/emu-harness/README.md) — backends (Mesen 2, BizHawk) × machines (NES) as plug-ins: lockstep, savestates, per-frame RAM traces.
- [Pokémon Gen 1 — 170,000 Sampled Battles a Fixed Policy Could Solve Exactly](../research/gaming/pokemon-gen1-1v1-tournament.md) — a hand-built priority-checklist battle AI ("the brain"); the ranking is of (Pokémon × moveset × policy), not Pokémon
- [Board-Game Simulation Channels — Perfect Play, Board Odds, Forced Win](../research/gaming/sim-channels/README.md) — three YouTube channels that turn board-game strategies into bots and run millions of games
- [Catan — Perfect Play vs Board Odds vs Forced Win](../research/gaming/sim-channels/catan.md) — varied openings, robber, trading agree; cities/ore-wheat/ports/seat disagreements traced to opponent and label differences
- [Ticket to Ride — Perfect Play vs Board Odds (+ Minesweeper)](../research/gaming/sim-channels/ticket-to-ride.md) — the 83% hoarder is a clock exploit of slow bots; both agree on skipping the face-up locomotive
- [Solved Games — Board Odds' Checkers, Connect 4 and Othello](../research/gaming/sim-channels/solved-games.md) — the principle → search → perfect ladder measured: best Checkers tip 53.5% vs 6-move search 97.5%; Connect 4 principle player 80%, look-ahead 95%, solver unbeaten; Othello best rule 94.7% but 3-move search beats it 91.8%
- [The Margin Sets the Intelligence — Weak Positions Are Where Players Separate](../research/gaming/margin-sets-player-intelligence.md) — how much intelligence a player needs grows as its margin shrinks: from a strong start every move survives and methods tie; Saito (NA1) goes 1.7% script → 6.7% rule order → 8.3% formula-EV player. Develop smarter players on weak positions
- [Rules Are Cached Search — Where the Rules Run Out](../research/rules-and-search.md) — rules as cached search over bounded windows; the remainder needs search (Minesweeper, Sudoku, NA1, morality, P vs NP)
- [The Phase-Agnostic Engine — One Evaluation Across Every Time Scale](../research/gaming/phase-agnostic-evaluation.md) — one evaluation, phase computed from the position; applied to NA1
- [risk-table-lab](../projects/risk-table-lab/README.md) — A small Risk engine built to answer one question from a recorded game: can a careful player survive a violent table? It became a study in how to tell whether an AI-built player…
- [Civilization Revolution — Evidence and Open Gaps](../projects/game-annotation/civ-revolution/evidence.md) — What is known about the real game's rules, where each fact comes from, and what still has to be measured.
