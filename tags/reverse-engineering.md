---
published: true
layout: layouts/page.njk
title: "Tag: reverse-engineering"
permalink: /tags/reverse-engineering/
---
# reverse-engineering
> Files about reading, annotating, and explaining existing code at a system level.

- [Game Annotation Series](../projects/game-annotation/README.md) — narrating already-disassembled code at a layer the comments don't reach
- [TIA Reference](../research/atari-2600/tia-reference.md) — Atari 2600 chip docs distilled for source-reading
- [NES Research](../research/nes/README.md) — PPU/APU/Mappers references distilled for source-reading
- [Transpilation as a Grounding Strategy](../research/transpilation-as-grounding.md) — the RE payoff: bytecode→C transpile (Nobunaga's Sea-16 VM) as the general technique, COBOL modernization as the application
- [APU Reference (NES)](../research/nes/apu-reference.md) — Load-bearing facts about the Audio Processing Unit (integrated into the Ricoh 2A03) for reading NES sound code.
- [NES Mappers Reference](../research/nes/mappers-reference.md) — The cartridge logic that extends the NES beyond its base 32 KiB PRG / 8 KiB CHR address space.
- [PPU Reference (NES)](../research/nes/ppu-reference.md) — Load-bearing facts about the Picture Processing Unit (Ricoh 2C02) for reading NES source code.
- [KOEI AI & combat evolution (5-decompiler study)](../research/gaming/koei-ai-combat-evolution.md)
- [L'Empereur — the two-tier turn (NES→SNES design hinge)](../research/gaming/lempereur-two-tier-turn.md)
- [Breaking Down an SNES Cart — the teardown method](../research/gaming/snes-cartridge-teardown.md) — the SNES analog of the NES chip references: header/mapping/memory-map/subsystems, grounded in the SNESdev wiki
- [SNES teardown — `snes-decompiler`](../projects/game-annotation/snes/README.md) — process-table pointer for the target-agnostic SNES teardown substrate (verified header/mapper tools)
- [KOEI's portable VM (SNES ROTK2 reversal)](../research/gaming/koei-snes-portable-vm.md) — first KOEI SNES title reversed; byte-for-byte portable bytecode VM, faithful port + facelift (NES↔SNES comparison)
- [DREAM — goto-free control-flow structuring](../research/reverse-engineering/dream-goto-free-structuring.md) — reaching-conditions (not node splitting) resolve shared tails; the decompiler-output experiment
- [The Rosetta Stone Method](../method/rosetta-stone-method.md) — learn new hardware by anchoring the unknown machine against a portable program you already understand (KOEI's cross-platform VM as the exemplar)
- [Gemfire (SNES) fully decompiled](../research/gaming/gemfire-snes-decompiled.md)
- [Nobunaga's Ambition (SNES) compiled native — no VM](../research/gaming/na1-snes-native-port.md) — native-65816 exception proven 3 ways (no fetch loop / no dispatch table / native `main`); reachability walk 0 conflicts; built a native 65816→C decompiler reusing the DREAM structurer
- [NA1 NES↔SNES — grading two blind reverse-engineerings](../research/gaming/na1-nes-snes-blind-regrade.md) — SNES-derived vs NES-derived, all 5 sections converge (record bytes, Grow formula, event cadence, weakest-neighbour AI, 8-stat combat table); create-then-check method
- [Battlezone (1980) — 3D Without a Multiply Instruction](../research/gaming/battlezone-mathbox.md) — a complete third-party disassembly read as a specimen: what the pipeline actually does, verified against the listing (no software mul/div exists anywhere in the ROM), with cycle counts derived rather than assumed
- [Arithmetic Scarcity and the 3D Problem](../research/gaming/arithmetic-scarcity-3d.md) — hub for the 3D-under-scarcity specimens; Battlezone grounded from primary source, Elite/Doom/Ultima marked as unwalked stubs so the grounding gap stays visible
- [Stellar 7 (1983) — The Same Game Without the Coprocessor](../research/gaming/stellar7-software-3d.md) — the control specimen for the arithmetic-scarcity hub; reading the source overturned the hub's own strategy-2 claim (software 3D does *not* preserve geometric freedom — it constrains the representation)
- [Arithmetic as a Purchase — Sixty Years of Paying for Multiply](../research/arithmetic-as-a-purchase.md) — uses the vault's own decompiled evidence as a specimen: KOEI's `$C1:F800` 32-bit math library wrapping the SNES hardware mul/div registers, read off a real ROM rather than a spec sheet
- [Bandit Kings of Ancient China (NES)](../projects/game-annotation/nes/bk/README.md) — **Game 6** in the KOEI NES decompiler family — decompile order, not release order.
- [Gemfire (NES, 1992)](../projects/game-annotation/nes/gemfire/README.md) — **Game 7** in the KOEI NES decompiler family (decompile order, not release order — L'Empereur is
- [Gemfire (SNES)](../projects/game-annotation/snes/gemfire-snes/README.md) — The second KOEI SNES title reversed — and the pass that exposed the trampoline bug in
- [Genghis Khan (NES)](../projects/game-annotation/nes/gk/README.md) — Design clock **1987**; Famicom port 1989-04-20.
- [KOEI tools — the shared engine toolchain](../projects/game-annotation/koei/README.md) — **Tools node, not a title index.** One studio, one bytecode-VM engine lineage, two consoles.
- [L'Empereur (NES, 1991)](../projects/game-annotation/nes/lemp/README.md) — **Game 8** in the KOEI NES decompiler family.
- [LADS — byte-exact reconstruction](../projects/lads/README.md) — A reconstruction of **LADS**, the memory-resident 6502 assembler from Richard Mansfield's
- [Lowering Atlas](../projects/game-annotation/nes/na1/lowering-atlas/README.md) — Sibling tooling to the NA1 decompiler, in the **same repo**: compile *known* C control-flow
- [NA1 — Nobunaga's Ambition (NES)](../projects/game-annotation/nes/na1/README.md) — The bytecode-VM decompiler that outgrew annotation and became the series' crucible.
- [NES / Famicom — system node](../projects/game-annotation/nes/README.md) — The 6502 + PPU substrate and every title decompiled on it.
- [NES system tools — rendering & emulator integration](../projects/game-annotation/nes/tools/README.md) — The **target-agnostic** NES tooling: rendering, and Mesen (emulator) integration.
- [ROTK1 — Sangokushi (NES)](../projects/game-annotation/nes/ro3k/README.md) — The earliest title in the KOEI NES decompiler family, and the baseline the other four are read
- [ROTK2 — Sangokushi II (NES)](../projects/game-annotation/nes/rot3k2/README.md) — Design clock **1989**; Famicom port 1990.
- [ROTK2 — Sangokushi II (SNES)](../projects/game-annotation/snes/rot3k2-snes/README.md) — The first KOEI **SNES** title reversed, and the title that proved the portable VM from both sides.
- [SNES system tools — `snes-decompiler`](../projects/game-annotation/snes/tools/README.md) — The **target-agnostic** substrate for taking apart *any* SNES cart: 65C816, LoROM/HiROM detection,
- [The comparison studies — paired deep-reads](../projects/game-annotation/comparisons/README.md) — The four titles the series started as, organized in **paired comparisons**.
- [Aerobiz (SNES)](../projects/game-annotation/snes/aerobiz-snes/README.md) — The third KOEI SNES title, and the first one that isn't a port of a decompiled NES game.
- [An AI Speedruns NES Zelda — the Harness, the Journal, and What Transfers](../research/gaming/zelda-ai-speedrun-harness.md) — RAM as eyes, ROM tables decoded, disassembly read; the instrument-not-the-game lessons
- [The AI Decomp Wave — Outside Confirmation](../research/ai-decomp-wave.md) — agent decompilation's "answer key" = the vault's correctness oracle; flashy ports/mods vs. mechanics; idea/expression legality
- [REA (Reverse Engineer Anything) — Candidate Tool and Harness Teardown](../research/reverse-engineering/rea-candidate-tool.md) — MCP harness driving Ghidra/IDA; teardown vs. our harness (borrow: evidence records, unknowns registry); blocked on MOO1 because half of STARMAP is an FBOV overlay; 8-bit = raw 6502 only
- [zappatic — Reverse Engineering MOO1](../research/gaming/moo1/zappatic-re-stream.md) — stream digest: data-first DOS RE, save/RAM layout, caps, diplomacy, events; cross-checked vs 1oom
- [Data-First RE](../method/data-first-re.md) — name the data first when the static↔runtime address join is broken (DOS real mode); the oracle ladder
- [MOO1 Diplomacy — Three-Way Cross-Check](../research/gaming/moo1/xcheck-diplomacy.md) — stream × OSG × 1oom, diplomacy mechanics
- [MOO1 Random Events — Three-Way Cross-Check](../research/gaming/moo1/xcheck-events.md) — stream × OSG × 1oom, random events
- [moo1-re](../projects/moo1-re/README.md) — MOO1 DOS v1.3 reverse engineering: dual save decoder, EXE table verifier
- [The RE Build Tool](../method/re-controller.md) — draft: an LLM verb surface over emu-harness plus a phase plan with a gate per phase, the CyborgDJ controller pattern applied to disassembly projects
- [RE Build Tool Lessons](../method/re-controller-lessons.md) — ~90 disassembly-method lessons from the memory store, vault and title repos, sorted by phase with sources
- [Taking emu-harness to the other three](../projects/game-annotation/comparisons/harness-expansion.md) — plan for 2600 / Intellivision / Atari 800 harness passes
- [Mappy (Famicom) — `mappy-decompiler`](../projects/game-annotation/comparisons/mappy/README.md) — pointer to the Mappy code repo; the first title through all nine emu-harness phases
- [The Legend of Zelda (NES) — `Zelda1-decompiler`](../projects/game-annotation/zelda1/README.md) — pointer to the Zelda 1 repo: a skeleton on the standard layout (the overworld, EXACT 128/128); the first banked native title
- [When There Is No Oracle: LEST's Testing Rules and Ours](../method/lest-testing-vs-re-rules.md) — build a measure, then distrust it; four adopted rules
