---
published: true
layout: layouts/page.njk
title: "Tag: nes"
permalink: /tags/nes/
---
# nes
> Files about the Nintendo Entertainment System / Famicom — 2A03, PPU (2C02), APU, mappers, and the games written for them.

- [NES Research](../research/nes/README.md) — platform overview; 2A03 vs 6507 comparison; the storytelling-vs-logic axis
- [PPU Reference](../research/nes/ppu-reference.md) — Picture Processing Unit (Ricoh 2C02): registers, NMI, OAM, scrolling, frame timing
- [APU Reference](../research/nes/apu-reference.md) — Audio Processing Unit: 5 channels, envelope/sweep/length-counter autonomy
- [Mappers Reference](../research/nes/mappers-reference.md) — NROM through MMC5; what cartridge logic enables
- [Game Annotation Series — moved to standalone repos](../projects/game-annotation/README.md)
- [KOEI AI & combat evolution (5-decompiler study)](../research/gaming/koei-ai-combat-evolution.md)
- [L'Empereur — the two-tier turn (NES→SNES design hinge)](../research/gaming/lempereur-two-tier-turn.md)
- [Arithmetic as a Purchase — Sixty Years of Paying for Multiply](../research/arithmetic-as-a-purchase.md) — the MMC5 as math coprocessor (`$5205/$5206`), confirmed in use across the vault's decompiled KOEI ROMs; divide stayed in software
- [Bandit Kings of Ancient China (NES)](../projects/game-annotation/nes/bk/README.md) — **Game 6** in the KOEI NES decompiler family — decompile order, not release order.
- [Gemfire (NES, 1992)](../projects/game-annotation/nes/gemfire/README.md) — **Game 7** in the KOEI NES decompiler family (decompile order, not release order — L'Empereur is
- [Genghis Khan (NES)](../projects/game-annotation/nes/gk/README.md) — Design clock **1987**; Famicom port 1989-04-20.
- [KOEI tools — the shared engine toolchain](../projects/game-annotation/koei/README.md) — **Tools node, not a title index.** One studio, one bytecode-VM engine lineage, two consoles.
- [L'Empereur (NES, 1991)](../projects/game-annotation/nes/lemp/README.md) — **Game 8** in the KOEI NES decompiler family.
- [NA1 — Nobunaga's Ambition (NES)](../projects/game-annotation/nes/na1/README.md) — The bytecode-VM decompiler that outgrew annotation and became the series' crucible.
- [NES / Famicom — system node](../projects/game-annotation/nes/README.md) — The 6502 + PPU substrate and every title decompiled on it.
- [NES system tools — rendering & emulator integration](../projects/game-annotation/nes/tools/README.md) — The **target-agnostic** NES tooling: rendering, and Mesen (emulator) integration.
- [ROTK1 — Sangokushi (NES)](../projects/game-annotation/nes/ro3k/README.md) — The earliest title in the KOEI NES decompiler family, and the baseline the other four are read
- [ROTK2 — Sangokushi II (NES)](../projects/game-annotation/nes/rot3k2/README.md) — Design clock **1989**; Famicom port 1990.
- [The comparison studies — paired deep-reads](../projects/game-annotation/comparisons/README.md) — The four titles the series started as, organized in **paired comparisons**.
- [An AI Speedruns NES Zelda — the Harness, the Journal, and What Transfers](../research/gaming/zelda-ai-speedrun-harness.md) — NES Zelda bot, glitchless 37:02
- [emu-harness — drive emulators from Python](../projects/game-annotation/emu-harness/README.md) — backends (Mesen 2, BizHawk) × machines (NES) as plug-ins: lockstep, savestates, per-frame RAM traces.
- [Mappy (Famicom) — `mappy-decompiler`](../projects/game-annotation/comparisons/mappy/README.md) — pointer to the Mappy code repo; the first title through all nine emu-harness phases
- [The Legend of Zelda (NES) — `Zelda1-decompiler`](../projects/game-annotation/zelda1/README.md) — pointer to the Zelda 1 repo: a skeleton on the standard layout (the overworld, EXACT 128/128); the first banked native title
- [Zelda on a Stock Commodore 64: a From-Scratch Port](../research/gaming/zelda-c64-port.md) — from-scratch NES Zelda port to a stock C64; the hardware gap and three ways to move a game
