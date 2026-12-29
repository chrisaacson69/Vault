---
status: active
created: 2026-06-05
published: true
layout: layouts/page.njk
title: "Method — a library of good procedure"
permalink: /method/
---
# Method — a library of good procedure
> How to run hard, agent-driven projects without drifting. Process is craft, not science — these pages are **living playbooks of warning signs and moves**, accreting one hard-won lesson at a time. Distinct from `career/` (job-search is one downstream consumer of this, not the parent) and `research/` (topic exploration, not how-we-work).

**Links:** [Praxis: Agent Teams](../research/economics/praxis-agent-teams.md) (the economic theory of why agent teams work), [Transpilation as a Grounding Strategy](../research/transpilation-as-grounding.md), [The LLM Grounding Problem](../research/llm-grounding-problem.md)

## Entries

- **[How the Vault Works](./how-the-vault-works.md)** — the overview for a first-time reader: how something learned becomes a rule and a check, and what still isn't enforced.
- **[Process Map](./process-map.md)** — every rule for how we work, by job (plan, execute, reflect, remember, control) and by what enforces it (tell, show, check, block), with a pointer to each rule's home.
- **[What Keeps Coming Up](./lessons-across-projects.md)** — start here: eight lessons on working with AI that recurred in more than one project, each with its cases.
- **[The Anchor Method](./anchor-method.md)** — the spine: drift is the enemy, the gate is the anti-drift anchor that *proves grounding*; install the strongest anchor your current grounding allows and upgrade it toward a hard gate as grounding crystallizes; the director owns recalibration (a convergence gate, via divergent-approach tournaments). Born from the NA1 decompiler; tested against the projects that drifted.
- **[Running an Agent: Five Jobs and a Harness](./agent-run-control.md)** — the *control* end, from Soheib Kiani's three agent videos: a table of allowed moves, a number that says "stuck", runs that survive a crash, and *tell, show, check, block* for choosing how hard to enforce a rule. Worked example: the gap in our own `raw/` guard, and closing it.
- **[Specimen & Thesis — The Two-Altitude Ledger](./specimen-and-thesis.md)** — the developed form of the Anchor Method's "seam discipline": vault work lives at two altitudes (the dated, source-anchored **specimen** vs the portable **thesis** it feeds), kept in separate pages and joined by a **two-way ledger**. The downward half (thesis→its specimens) rots because hubs predate their evidence; the cures are *promote, don't trap* and *memory is not the artifact*. Discovered auditing the debate corpus; tested against Monopoly/MoO/MoM (all fail).
- **[Author Web, Derive Hierarchy](./author-web-derive-hierarchy.md)** — the organizing law for *generative* work: exploration discovers structure you can't pre-file, so keep the substrate write-optimized (web) and *derive* the read-optimized hierarchy (indexes, ledgers, audit) with tooling, after the shape emerges. A tree severs the lateral edges a sprawling project radiates; the web holds them. The difficulty of a big vault is the cost of compounding, paid down by deriving — not by suppressing exploration. Specs the derive-the-ledger generator.
- **[The Rosetta Stone Method](./rosetta-stone-method.md)** — how to learn *unfamiliar hardware*: don't read the chip manuals first — find a **portable program you already understand running on it** and let the known semantics decode the unknown silicon (find the interpreter, anchor the opcode table byte-for-byte, follow a syscall into the chip). Inverts learn-hardware-first; the Anchor Method applied to *learning* — the known-semantics crib is the anchor, and a cross-platform sibling is a free oracle. Depends on someone else's portability discipline (a portable VM, not hand-ported native code); KOEI is the exemplar, proven across 6502/65C816. Generalizes to any cross-platform engine (SCUMM, Z-machine, AGI).

- **[Data-First RE](./data-first-re.md)** — the *classification* consequence for targets whose runtime addresses don't map cheaply onto the disassembly (DOS real mode: relocation, overlays, a loader EXE): start from persistent state — save-file stride → live RAM → perturb-and-observe → canaries both ways — and reach code only through watchpoints on already-named data. Carries the **oracle ladder** for confirming a probed field against artifacts that didn't come from the probe. Specimen: zappatic's MOO1 stream.

- **[Building Swarms — Token Rules as Architecture](./swarm-construction-rules.md)** — the *construction* end: Nate B. Jones's 15 token rules are single-agent hygiene, but **at fan-out every per-agent overhead is paid N times** (55k of tool definitions × 12 agents = 660k before any work), which promotes habit into architecture. Rule-by-rule translation to swarm form; rule 3 becomes the *definition of an agent boundary*, rule 4 (carry the answer, not the argument) is load-bearing, rule 10 (scope tools per agent) is the highest-leverage change in a wide fan-out. Diagnoses the whole-context-copied-to-every-agent anti-pattern as **the symptom of having no substrate** — with nothing durable to point at you must ship the history, making the swarm maximally expensive *and* maximally opaque at once. Its governance twin is [The Substrate Is the Governing Mechanism](../research/substrate-as-governance.md).

- **[Watching the Solver Learn](./watching-the-solver-learn.md)** — the *observation* end of the anti-drift problem: when you iterate a solver, convergence speed is set by whether you can **see what it is currently doing**, because reward/objective bugs are **behavioural** — they crash nothing, fail no test, and yield a confidently-useless agent while every metric climbs. Prescribes the layer the vault's solver projects lack (a live view of the artifact acting + training telemetry: smoothed *and* raw objective, a confidence signal, a bounded cost metric, an event log that doesn't interrupt the run), plus fixed-size perception, action rate as a planning-horizon choice, and *run the curriculum with a from-scratch control*. Carries one evaluation law: **a benchmark the agent can shrink is not measuring the difficulty on its label.** Worked from Pezzza's PPO gladiator (C++/SFML).

- **[The RE Build Tool](./re-controller.md)** — the build tool for disassembly projects: a phase manual with a gate per phase (emu-harness `PHASES.md`) plus the `status` verb over each project's own `re-roadmap.toml`, the [CyborgDJ controller](../research/cyborgdj-inference-interface.md) pattern applied to RE. Folds in the projects' lessons ([by phase](./re-controller-lessons.md)); first trial on Mappy.

- **[When There Is No Oracle: LEST's Testing Rules and Ours](./lest-testing-vs-re-rules.md)** — with no lower artifact, build a measure, then distrust it: doubt welcome numbers, hold cases out, the eye vetoes, dead ends carry evidence. Adopted from NA1 practice and LEST, a solo C64 project written with Claude

## Where this sits in the web

This is part of the larger *"how computer science & engineering is changing under these tools"* theme — the same neighborhood as [LLM grounding](../research/llm-grounding-problem.md), [principled LLM code](../research/principled-llm-code.md), the hierarchy-vs-web question, and the project case studies. In a web vault a node's identity is its **links**, not its folder — so reach these from wherever the thread leads.

## Tags
[agent-teams](../tags/agent-teams.md) · [methodology](../tags/methodology.md)
