---
status: active
created: 2026-06-22
published: true
layout: layouts/page.njk
title: "Civilization Revolution — Project Hub"
permalink: /projects/game-annotation/civ-revolution/
---
# Civilization Revolution — Project Hub
> The next title in the [Game Annotation Series](../README.md), but a **different method**: a **strategy/game-design analysis grounded in community tables + small exploratory models**, now backed by other people's published work on the Xbox 360 code. We don't decompile it ourselves. This folder is the working home for that data and tooling; the portable thesis lives in `research/gaming/`.

**Thesis (the deliverable):** [Civilization Revolution — The City-Builder That Plays as a Rush](../../../research/gaming/civ-revolution-wide-rush.md) — the intended city-builder collapses into an opening decapitation rush + a wide-expansion MIRR snowball; building tall, culture, and the game's designed identity are *dead verbs*.
**Frameworks it instantiates:** [The Dead-Verb Test](../../../research/gaming/dead-verbs-mechanism-viability.md) (specimen #2), [The MIRR 4X Framework](../../../research/gaming/mirr-4x-framework.md) (live confirmation), [The Hollow Opponent](../../../research/gaming/hollow-opponent-perceived-depth.md), [Dominance-Frontier Lens](../../../research/dominance-frontier-lens.md).

## Why a project, not just vault pages
The thesis pages are portable theses (they stay in `research/gaming/`). This project exists to hold the
things a research page shouldn't: the **structured game data** and the **engines/generators** we build to
explore the strategy space (the CivRev analog of NA1's sim/tools). Started in-vault; extract to a sibling
repo later only if a real code base grows (as NA1 did on 2026-06-05).

## Structure
- **[`evidence.md`](./evidence.md)** — start here: sources, what is known about each rule, corrections to the tables, what is still open.
- **[`data/`](./data/README.md)** — the game tables. Raw Tier-1 captures live in the vault's `raw/civrev-*.md`
  (source of truth); `data/` is for the *structured* (JSON/CSV) versions the tools consume, once built.
- **[`tools/`](./tools/README.md)** — engines/generators: a tech dominance-frontier calculator, a
  wide-vs-tall model, and a planned opening-rush feasibility model. See *Built* below.
- **Thesis** — `research/gaming/civ-revolution-wide-rush.md` (portable, stays in research).

## Grounding status
**Captured (Tier-1, community wikis), in `raw/`:** technologies, wonders, units, buildings, civilizations,
great people, relics, terrain, combat modifier structure, resource→tech map. See
[`raw/civrev-civilopedia-tables.md`](../../../raw/civrev-civilopedia-tables.md) and its four companion files.

**Checked against the code 2026-12-31:** the June "no usable oracle" verdict covered iOS, CivRev2 and DS but
never the Xbox 360 version, which has a native Windows port and published formulas. Most parked gaps now have an
answer. AI opening tempo and contact immunity don't. Full state: [evidence.md](./evidence.md).

## Built
- **`tools/tech-frontier.py`** — dominance frontier over the first-discover bonuses; found the 4-of-46
  thin spine + the 1→2-city rush-order flip.
- **`tools/trap-detector.py`** — dead-end-leaf + dominated-unit detector; Navigation is the lone tech-trap.
- **`tools/wide-vs-tall.py`** — best settling plan against best one-city plan; settling pays from about turn 32–38
  ([results](./tools/README.md#wide-vs-tall--first-results)).
- **`tools/civrev_data.py`** — shared single-source data, grounded to `raw/`.

## Next steps
1. **Rules spec**, then combat, then a one-city economy: see [evidence.md](./evidence.md#next).
2. **Structured data** — convert the `raw/` tables into `data/` JSON, with the corrections applied.
3. **v2 axes** for the tools (unit *capability* value; civ-start modifier; option-value/variance) — see
   `tools/README.md`.

## Tags
[games](../../../tags/games.md) · [strategy](../../../tags/strategy.md) · [game-ai](../../../tags/game-ai.md) · [game-theory](../../../tags/game-theory.md)
