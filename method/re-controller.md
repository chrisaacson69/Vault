---
status: active
created: 2026-10-26
published: false
layout: layouts/page.njk
title: "The RE Build Tool"
---
# The RE Build Tool — an LLM interface to the toolset, plus a phase plan
> The emu-harness consolidation (rows A–R, closed 2026-10-26) gave every disassembly project one tool
> library. What is missing is a **build tool** (first called the controller): an agent-facing guide that knows the
> order of work, what proves each phase done, and where each project stands. It mirrors
> [CyborgDJ as Controller](../research/cyborgdj-inference-interface.md): the library is the tool
> surface (MCP-shaped), inference holds the plan, deterministic code does the busywork. **Chris's
> decisions of 2026-10-26 are below. Built 2026-10-26:** the manual (emu-harness `PHASES.md`), the phase
> table (`emu_harness/build/phase_table.toml`), the first verb `status`, and the roadmap template; first trial
> on Mappy (see [Built](#built-2026-10-26)).

**Links:** [Process Map](./process-map.md) · [Running an Agent: Five Jobs and a Harness](./agent-run-control.md) (a table of allowed moves, which the phase table resembles) · [When there is no oracle](./lest-testing-vs-re-rules.md) · [Lessons, by phase](./re-controller-lessons.md) (the ~90 lessons this folds in, with sources) ·
[CyborgDJ as Controller](../research/cyborgdj-inference-interface.md) (the same pattern for DJ work) ·
[The Anchor Method](./anchor-method.md) (every phase ends at a gate) · [Data-First RE](./data-first-re.md) ·
[The Rosetta Stone Method](./rosetta-stone-method.md) · [Building Swarms](./swarm-construction-rules.md) ·
[REA teardown](../research/reverse-engineering/rea-candidate-tool.md) (inference driving RE tools over MCP) ·
[An AI Speedruns NES Zelda](../research/gaming/zelda-ai-speedrun-harness.md) ·
[Project SDK](../projects/CLAUDE.md) · the walks (emu-harness `PHASES.md` §5, `workflows/`) ·
[emu-harness](../projects/game-annotation/emu-harness/README.md) (`MIGRATION.md` = the row table and the revisit list)

## The idea, in Chris's words
> *"less python, and more agent instructions.. what order to use the tools, how to breakdown everything.. a
> guide to walk along the projects."* — and, on the CyborgDJ parallel: *"the idea of an LLM interface to the
> library as well as an instruction plan is exactly what I had in mind."* (2026-10-26)

## Two halves
| CyborgDJ | RE controller | State |
|---|---|---|
| dj-score / dj-render: one service per use case | emu-harness rows A–R | built; ~40 modules, each with its own CLI |
| MCP verbs over the services | **one verb set, JSON out, per project** | to build (half 1) |
| Inference holds the set; deterministic render/verify | **a phase plan with a gate per phase** | to write (half 2) |
| Knob sweeps: inference configures, code turns | walks: inference names, guards and regen check | built as the walk skills |

## Half 1 — the tool surface
One entry point, `py -3.14 -m emu_harness <verb> <project> [--json]`. It resolves the project by
logical name and its profile, and returns records rather than prose. An MCP server is the same verbs
in a different package. The CyborgDJ page's open question applies unchanged: *the server is packaging,
the substrate is the value*, so CLI-with-JSON first and MCP when a non-shell client needs it.

| Verb | Phase | Library |
|---|---|---|
| `status` | all | the project's phase table (below) |
| `classify` | 0 | `machines/{nes,snes}` header/mapper; VM fingerprint (`vm/koei` titles, native floor) |
| `recon` | 1 | vectors, bank windows (`machines/nes/memory.window_votes`), `passes/strings`, records |
| `discover` | 2 | `cpu/m6502/descent`; VM: `vm/koei` native floor + decode; native: `cpu/m6502/coverage` + `passes/native` |
| `callgraph`, `order`, `frontier` | 3 | `passes/callgraph`, `walk/prep` |
| `xref`, `strings`, `fields` | data | `vm/koei/nes/dataxref`, `passes/strings`, `passes/native.field_census` |
| `apply` (guarded) | naming | `walk/guard` (the walk skills call it) |
| `decompile`, `listing`, `labels` | presentation | `vm/koei` decompiler + gates, `passes/listing`, `backends/mesen/labels` |
| `render` | assets | `machines/nes/ppu` + `canvas`, `vm/koei/nes/assets` |
| `run`, `watch`, `snapshot`, `trace` | live | `backends/mesen`, `machines/nes/live`, `machines/nes/trace`, `machines/nes/bus` |

## Half 2 — the phase plan
Every phase names its tools and the **gate** that proves it done. Inference is spent only where a lower
artifact can check it, and sequentially.

| # | Phase | VM track (KOEI) | Native track | Gate (exit) |
|---|---|---|---|---|
| 0 | **Classify** | fingerprint: fetch-decode loop, 256-entry dispatch, trampoline | turn-based or real-time; is the static↔runtime join cheap? | the one fact that dictates the method, written down with its evidence |
| 1 | **Recon** | match the closest sibling, seed the profile; **re-derive the shared toolchain's assumptions on this title** | vectors, mapper, bank windows | every bytecode bank tiles with 0 errors *from a walker that can fail*; windows from evidence |
| 2 | **Code discovery** | native floor (signatures vs ALL siblings), census every call method | trace → descent → dispatch / stored-pointer / pointer-table passes | 0 walker conflicts; every jump table read in full; phantoms dropped |
| 3 | **Data, pure lane** | strings, manual→schema, ~20 hot globals | same | oracle lanes deterministic; schema per title, offsets `field+N` until code proves them |
| 4 | **Structure** | call graph, leaves-first order | same | primitives probed against the live handler; round-trip byte-identical |
| 5 | **Naming** | label → data (provenance + analytical) → var walks; bottom-up, then top-down verify | same | proposals verified at a lower artifact; the guard holds; no placeholder names |
| 6 | **Presentation** | the source ladder: asm → labelled → bytecode → raw C → structured C | asm → labelled | regenerated by shared tools; structuring "good enough" (G1) |
| 7 | **Assets** | render from ROM via the library; run the sound engine headless | same | matches the live PPU; the APU stream matches the live APU |
| 8 | **Live verification** (a source of oracles from phase 1 on) | snap protocol, run the handler | run the game's own routine over live RAM, every input | a planted fault fails the check |
| 9 | **Documentation** (the companion track's first gate) | `build.doccheck` over the current-state pages | same | every quoted name-address pair matches the registry; nothing published points at a retired file |

Each phase also ends with **register and hand back**: update the project's state, flow findings to the
vault, and write a "next session" entry. One phase or one revisit per session.

## Per-project state
Each project keeps its own **roadmap of where it is**: a phase table (phase, status done / partial / n.a.,
the gate's last result and date, the emu-harness commit it ran on, open revisit items). The tool reads it
(`status`) and starts a session at the first phase that isn't done, or whose gate is stale against the
current toolset. The tool and its manual live in emu-harness; nothing project-specific lives there.

## Decisions (Chris, 2026-10-26)
- **Homes.** The phase manual and the tool live in **emu-harness**, outside the title repos (each
  disassembly is its own project, as CyborgDJ sits outside its libraries). **Per-project state lives in
  each project**: a roadmap of where it is. *"I get that I said 'controller', but it is basically a build
  tool for each project."*
- **Sessions and agents.** One project per session. An agent per phase is fine; spamming agents for
  inference is not. The trouble was the tokens/hour cap: agents burned it fast *and* used more tokens in
  total. *"rather have high-quality inference sequentally than burn tokens on cross talk."* Waiting for a
  linear pass is acceptable.
- **Interface.** Keep it simple (a CLI) while trying it out. It may replace some existing skills.
- **Oracles.** The aim is to **become the oracle**; sources are often untrustworthy. The failure seen most
  was the tool **copying oracle code instead of deriving fresh**. So a reference grades a finished
  derivation and is never its input, and a disagreement is settled by the lower artifact, which can
  show the reference was wrong. *"often the goal is to become the oracle as often the source is not
  trustworthy."*
- **Naming.** Bottom-up, then a top-down verify: that gave the best quality and may be enough. Whether a
  third pass adds value is open. **No generic names** where avoidable.
- **Fix now or defer.** Fix the toolset now; project revisits come later.

## Built (2026-10-26)
- **Manual:** emu-harness `PHASES.md`: per phase, the commands (CLIs where they exist; *library* where a
  title tool calls the function, each a candidate verb), the gate, and the lessons from the
  [lessons page](./re-controller-lessons.md). A test holds its headings and gate lines to `phase_table.toml`.
- **`py -3.14 -m emu_harness status <project> [--json]`** reads `<project>/re-roadmap.toml` and starts
  the session at the first phase not done, or done with a **stale** gate: each phase lists the library
  paths its gate depends on, and a commit after the gate's recorded emu-harness commit that touches
  them makes it stale (git is asked; "unknown" never reads as fresh). The project is a folder by the
  sibling convention (`mappy-decompiler`; until 2026-10-27 Mappy sat one level inside a sibling, `game-annotation/mappy`).
- **Trial, Mappy** (emu-harness `24f306e`..`0c8f8a0`, game-annotation `c167ed0`..): classify and recon re-checked on
  the library; discover, data, naming, assets, live partial; structure stale (row R touched its tools);
  9 open revisits, 4 of them new from filling the roadmap (named phantoms, address-keyed names,
  `render_level`'s path hacks, a README CRC32 that matches no CRC of the dump). Start: discover.
- **Format notes from the trial:** the gate's "every jump table / 0 conflicts" parts were never measured
  on Mappy, so "partial" is the honest status for most phases of a project built before the gates existed
  (expected: the roadmap is how the tool directs the project, not a grade). **Directing rule added:** an
  open revisit on a *done* phase moves the start there, since the item contests the gate (earliest phase
  first), so Mappy starts at recon.
- **Fixed in the trial (Chris: a reused tool should be fixed):** Mappy's `render_level.py` ran on
  nes-render and NA1's CPU through `sys.path`, with a private bus and PPU stub. The PPU register model
  became `machines/nes/ppuport.PPUPort` (shared with `trace.PPUWrites`, identical on 12 NA1 traces) and
  plugs into `Bus(ppu=)`; all 16 rounds are identical in VRAM and pixels. The change staled Mappy's
  discover gate (its tracer runs on `Bus`), which is the staleness check working.
- **Naming hazard:** `phases.toml` beside `PHASES.md` shared a stem on a case-insensitive disk, and a
  `.bak` of one overwrote the other; renamed `phase_table.toml`.

## First revisit: Mappy (2026-10-26)
The tool directed it (`status` → recon, then discover), one gate at a time. emu-harness `4eb3022`,
game-annotation `063687f`, `06b32e6`.
- **Recon:** the README CRC32 that matched no CRC of our dump is the same ROM. PRG and CHR are
  byte-identical; only the iNES header differs (NES 2.0 vs 1.0).
- **Discover, done.** The gate had never been *measured*, and measuring it found the passes making
  phantoms. 19 walker conflicts → 4, all named by `passes.native.explain` (3 `BIT`-skip handler trios,
  1 dead path after `bne`/`beq`). Two table reads ran one word into the next routine and invented
  `$EEA9` and `$FA3F`; **`$EEA9` had been given a name** (`init_object_slots_strided`) by the June
  walk. All 4 "stored-pointer installs" were data pointers, counters or a mis-pair. A JSR to a
  return-address-popping dispatcher hid an inline table of **18 handlers** nobody had found. Code
  recall vs the published disassembly 96.9% → 99.4%, graded after.
- **The revisit list was wrong too:** 2 of the 3 listed "phantoms" are real fall-through entries
  (traced, with JSR callers). The lower artifact settled it, as the oracle rule says.
- **Papercut, fixed** (emu-harness `0964b69`): `status mappy` now finds a project one level inside a sibling repo (`game-annotation/mappy`), and refuses two matches.
- **Data, done** (game-annotation `915da27`). Every lane ran the game's own code headless: the text
  writers over each table index, the attract demo, and the sound engine one voice at a time, on a
  read-logging bus. That gives exact data extents (3,996 of 5,541 non-code bytes) and the screen text.
  The object record was proven by a carry test over demo frames plus the draw code (X/Y were swapped
  in the per-address names). **The xref tool had been decoding data as code: 33% of its links were
  false**, which is where names like `$7B` = "draw_data_ptr" (really the items-left counter) came from.
  The sound engine had been named as an object system. Library candidate: the read-logging `Bus`.
- **Structure, done** (game-annotation `5fb573c`, emu-harness `2f252ef`). A call graph with **typed
  edges**: call, jmp, flows-into (one routine rolls into the next), dispatch, inline, task. Each routine
  is walked by its own flow with every other entry as a stop; 275/275 reached (was 64%). Chris drew a
  call tree by hand from the vectors before seeing it; graded against that, 27 of 31 pairs are direct
  edges and 4 pass through one roll-into, and it exposed two edge bugs. The graph also renders as an
  interactive call-tree page (generated from `call_graph.json`).
- **Naming, in progress** (game-annotation `ef9093a`). Three guarded batches (renames only, every listing byte
  unchanged): 26 renames, 21 new labels. **The better coverage made the code nameable.** `$C141` had been
  read as a table-overrun artifact; once the overrun was fixed it was plainly the game thread's frame
  yield, with 15 callers. That exposed Mappy's two threads with two stacks (Chris: the render loop draws at
  vblank, the engine runs when it is not drawing); chapter 1's "one stack" is corrected. The sound engine
  and its 18 stream opcodes are named, checked against every stream's ending. The top-down pass over the
  render thread renamed 6, among them `flush_dirty_attribute_bytes` (it never cleared anything). The game
  thread's top-down pass and the variable names come next.
- **Variables, first pass** (game-annotation `b03ad18`). 25 renamed, 10 dropped (no instruction touches
  them). The pause flag was proven by its sprites: the row at `$C123` spells PAUSE in the sprite pattern
  table. Shared names went from 22 to 18; the rest are gameplay state, to be named with the game thread.
- **Game thread, top-down chunks 1-3** (game-annotation `35ec83e`, `fb346cc`): the skeleton, the per-frame
  update, score and HUD, and the draw path. 28 routines and 17 variables.
- **Naming sent discover back** (emu-harness `df306f6`, game-annotation `ecc2a29`). Before naming the object
  states, a Mesen write-watch on the 9 state bytes logged each writer's PC. The player's state-10 writer ran
  inside "data": 63 bytes of door handlers behind a shared `JMP ($001C)` stub reached by JSR, with the table
  loaded in the caller, out of the back-scan's reach. The library now resolves such a stub at each caller.
  Recall went from 99.4% to 100.0%, and a CDL over three play logs now finds no executed byte left
  undecoded. **A later phase is an oracle for an earlier one:** the gate passed at 99.4%, and only naming,
  by asking who writes a byte, found the hole.
- **The object state machine** (game-annotation `2e9be69`). 42 renames and 5 new labels: the 21 handlers by
  state, the shared transitions, the doors, the door wave and the dropped objects. The evidence was the code
  plus a census of three play logs (each state's runs and successors, and each write with its writer's PC).
  Two old names were wrong about *who*: `player_caught` holds only for slot 0, and
  `check_object_player_collision` never involves the player. Graded after against the published
  disassembly's 13 state comments: no disagreement, and 10 states it leaves blank are now named.
- **The bonus-round table** (game-annotation `d1fa1c6`). No play log reaches a bonus round, so the census
  gained a warp: poke one byte (the round number) so that clearing round 1 enters a bonus round, and poke
  the player onto the goal to reach the last two states. **A warp is evidence for what a handler does, not
  for how the game gets there**, so the gate records it as a warp. Graded after: 10/10 agree. That includes
  a state the sibling calls "unused", for which the census and a code scan had independently found no writer.
- **The game thread, done** (game-annotation `7d4718c`..`461d276`, chunks 4-9). All 234 routines were
  checked against their code, grouped by subsystem rather than by depth: round setup, the per-frame
  updaters, physics, the flows around a round, the draw path, and the leaves. The code explained the game's
  rules: the 10 items are fixed and the doors are what change per round, trampolines heal when the player
  touches a floor, a cat aims at the player's floor and uses a ROM byte as its RNG, the bonus round lasts
  2,220 frames, and the last four stages repeat forever. It also turned up an unreachable invincibility
  switch. **A checked keep must be recorded:** until `apply_names` wrote "Kept", a name someone had verified
  looked exactly like one nobody had read, so a coverage count could not tell them apart. The earlier pass's
  34 render-thread and sound routines still carry that gap.
- **The ROM data, named** (game-annotation `3e10dee`..`008cbb7`). `/data-walk` ran on Mappy by *shape*, not
  by filename. Its frontier tools are NA1's, so Mappy got its own: one lists every absolute operand into
  undecoded PRG, with the named routines that read it (58 elements → 0). The other follows each labelled
  pointer table to its blobs, taking the table's length from what its reader indexes (106 blobs). All of
  it is provenance naming with no agents. Two presentation gaps surfaced on the way, both from Chris's
  eye or the guard: the 6502 vectors printed as `.byte`, and the listing began at the first routine, so
  the 49-byte copyright at `$C000` was missing. That copyright is also the cat AI's random source.
  **Check that a listing shows every byte exactly once**: here the only repeats are the three known
  bit-skip overlaps.
- **Variables, round 2** (game-annotation `e848d4e`). No variable name is shared any more (18 names had
  covered 37 addresses), and unnamed touched addresses went from 90 to 5, each explained (one is a
  bit-skip operand, not a variable). The game-thread naming made this mostly transcription: the proven
  meanings were already in the routine notes. Two conventions came out of it: table fields are named by
  table and offset (`door_kind`, `tramp_bounces_left`), and absolute references to one slot get a slot name
  (`slot2_cooldown`). One general catch: `$00` read as `lda $00,x` is zero page indexed by an address held in
  X, not a pointer, and naming it so makes `bcd_add` read correctly.
- **Naming done** (game-annotation `f7ad739`, Chris): no placeholder names and no open revisits; names that are
  only provenance stay generic but correct. Assets come next, starting with the sound.
- **Assets: the sound** (emu-harness `32244c3`, game-annotation `37eed53`). The game's sound engine runs headless,
  and its APU stream was checked against Mesen **write for write** before anything was synthesized: replay the
  game's triggers and engine calls in cycle order, then compare 14,045 writes. **Check the input before building the
  player.** The synthesizer is generic (emu-harness `machines.nes.apu`, every constant from nesdev, tested against
  its formulas), so NA1 gets it free. One finding came along: the note table is one chromatic octave, A1 to G#2,
  within 3 cents.
- **Assets: the pictures** (game-annotation `6a1d564`..`883ea2d`). Every labelled picture and sprite pose is drawn by
  the ROM's own routines, headless, in the game's palettes. The pictures named what the code could not: the "dropped
  objects" are bells, the bonus goal is a balloon with Goro inside, the late chaser is a coin (Chris confirmed). The
  listing now carries ASCII art and decoded text under each label, Adventure-style. **A tool should find things by
  address, not by name:** renaming the pictures broke the first gallery, which had parsed label names.
- **Data-structure comments** (game-annotation `9107678`): the listing opens with a RAM-structures header generated
  from vars.toml, and each ROM table carries its layout. **Comments generated from the symbol files cannot drift**
  from them. Hand-written ones could. All three repos pushed.
- **Live verification and the assets gate: Mappy done** (emu-harness `454ec4a`, game-annotation `950eb9d`).
  - **Live.** The game's own per-object step runs headless from every live RAM dump and reproduces the next one:
    425,547 steps identical over 10 runs. Poked warps reach every state play never does, and a one-instruction
    planted fault is caught.
  - **Assets.** Just after each round type's load, live VRAM equals the game's own loaders run headless, byte for
    byte, and Mesen's screenshot equals the library's frame pixel for pixel.
  - **What the 15 leftover differences turned out to be.** First, blink phases. Instead of whitelisting them, the
    run replays the game's own per-frame drawers with the frame counter, which needed the queue's one-frame lag
    measured on Mesen. Second, a timed HUD split. Third, a sprite-priority rule the library had wrong. The last
    two are now library fixes with tests. **Explain a residual difference by running more of the game, not by
    listing exceptions.**
  - A bonus round moves at once, so its snapshot frame is the one quiet frame, and the suite records why.
  - Chapter 10 summarizes the pass and corrects chapters 7-9. Chapter 9's "object animation VM" was the sound
    engine.

## Second revisit: NA1 (2026-10-27)
NA1 was the early attempt that set many of the rules, and it is the most worked-out title. It is also the
**root of the KOEI oracle chain**: every later title took its native names from NA1, so nothing had ever
graded NA1 (`native_floor` refuses it by design). Chris's aim for the revisit: check that the harness was
isolated properly. emu-harness `47e7f66`, na1-decompiler `38387b5`.
- **Filling the roadmap re-ran the vm gates**, and one failed. `cfg_gate` diverges on 3 of 499 subs, all
  three June "CERTIFIED" ext-op folds. Run on the ROM at the branch edges: `scale_div10_capcheck` is
  `ab > 10c ? 0xFFFF : ⌊ab/10⌋` (the certified `⌊ab/10⌋ >= c` fails 6 of 8 edge inputs), and `math32_3arg`
  returns `0xFFFF` for `c = 0` (the C divides by zero). The June grid had 9 points and none on a branch
  edge. The same formulas live in the simulator, so it is an open structure revisit. **A gate passes only
  if it can fail**, now found on the project that taught it.
- **Recon, done.** The listed revisit (retire a legacy opcode table "still read" by two tools) had the
  wrong premise, as Mappy's phantom list did: nothing read it. The real break was elsewhere. The appendix
  generator read a data file through the `na1dream` alias, and **an alias forwards modules, not package
  data**. It now reads the library's path, and the regenerated appendix picks up 4 operand lengths that
  row F2 measured on the handlers.
- **A guard had gone missing in a refactor.** The probe that caught NA1's 323 inverted compares (June) had
  been atticked as "archaeology" and no longer imported, and no harness gate checks compare direction:
  round-trip and CFG gates stay green while the C inverts every threshold. It is now
  `gates.compare_probe` (any title: 9/9, 90/90, with a planted swap in the tests). **An attic can hold
  guards, not just history:** the rest of NA1's attic is a revisit. Its table half used to pass silently
  when the table was missing; that half fails now.
- **A hand edit to a generated file** (`$A8`'s description) would have been lost on regeneration. It
  moved into the source table.
- **The entry doc drifted:** CONTEXT.md, the read-first file, routes to 6 tools that no longer exist. Open
  as a presentation revisit.
- **The 6502 half was the gap** (Chris: *"we seem to be able to document the KOEI code well, but not the
  6502"*). The labeled 6502 listing stays, regenerated by the shared tools, with bytecode shown as a pointer
  into the VM listing rather than as large data sections.
- **Discover, done** (emu-harness `4ed0685`, na1-decompiler `ca21d44`). In a KOEI fixed bank, native code
  and bytecode interleave, so the walk first masks the 135 bytecode bodies, using the round-trip encoder's
  extents. 335 native routines. Then **every PC in NA1's 14 old Mesen traces** (30.3 M fixed-bank steps,
  captured in June for other reasons) must be an instruction start or a bytecode stub: 0 holes. That check
  found the one piece of code nothing reached: `$F23C`, where every syscall returns. A syscall is a
  software interrupt (`PHP`, `JMP ($FFFE)`), so only `RTI` reaches it. **Old captures are a CDL you already
  have.**
- **Grading the root.** NA1 was graded against ro3k, and the bytes settled each disagreement:
  157/157 VM-handler names sit at their opcode's handler, and all 10 32-bit compare names hold on the live
  handler. One NA1 name was wrong (the illegal-opcode `BRK`, called a syscall trigger). Going the other way,
  **10 compare names in na2, bk and GemFire point the wrong way**. They were inherited from NA1 by
  signature, because a compare and its operand-swapped twin look identical to a fingerprint, and each
  carries a dedup suffix that gives it away. `compare_probe` now checks 32-bit compares on every title.
  **A fingerprint can carry a name, but it cannot carry a direction.**
- **The instrument was wrong twice and was checked each time:** a 32-bit readback that leaked the input's
  high word, and na2's profile pointing two entries past its real ext-op table. Read the table from the
  code that indexes it. The orphans were 5 dead library subs and 2 phantoms. A tighter phantom rule would
  drop real routines in 8 other titles, so it is logged with its numbers rather than applied.
- **Why KOEI's syscalls return by `RTI`** (Chris): the MMC1 carts never raise an IRQ, so KOEI used the IRQ/BRK
  vector as the syscall entry. Later titles (NA2, BK) moved to a private vector at `$FFF8`, which kept
  machines with working interrupts compatible.
- **Data, done** (na1-decompiler `ed1d865`, `4cba60c`). Writing even one name needed `source/` regenerated
  first. The regen script passed absolute paths, which put this machine's directory layout into ~1,000
  lines, and the engine writes no "do not hand-edit" banner. Both are fixed: 68 lines, each explained,
  and two runs give identical output. **Read a regen's diff by kind before committing it.** The lanes went
  to zero: 21 strings, 4 "tables" (3 of them short strings the lane misread as binary), and 10 of 20 hot
  RAM addresses, the other 10 being record fields. Names came from each address's readers:
  `player_daimyo` (compared with `fief_owner` where the game prints "Control %d") and `sram_save_signature`
  (compared with "KOEI"). One guess was wrong and the readers caught it: `$6193` is the relations matrix,
  and its 50 × 8 offset was a coincidence.
- **A data name changes rendering, not just a token** (`mem_7FE1` → name, `*(byte*)((i+X))` → `name[i]`).
  The engine's negation folding is textual too, so naming an operand flipped `!(a == b)` into `a != b`. The
  data apply checks each name against the literal it replaced, with those forms canonicalized for the named
  addresses only. A label planted on a code address fails it. The textual inverter goes to structure:
  a first-match split could invert the wrong operator.
- **Structure, first half** (emu-harness `4a7f90b`, `54be6fe`; na1-decompiler `b237a5f`). **Fix the
  instrument first:** `titles emulate` was a stub, so NA1's `oracle_run` became `titles.run_sub`. With it,
  the five 32-bit helpers were re-derived from their bytecode and checked over 15,317 inputs, including
  `$8000`, `$FFFF` and zero divisors. The June formulas had been unsigned: the bytecode sign-extends.
  Measuring the primitives found **a ROM bug in KOEI's `sdiv32`**: a negative divisor is
  one's-complemented, so the game divides by |d|−1. The bug is in every KOEI NES title that has the
  handler. The appendix had stated one guard correctly all along, and the June fold contradicted it.
- **A printed formula has no CFG.** The CFG gate had counted the overrides as CFG passes. Now each
  override's C sits next to a model, and the gate checks the model against the ROM by value:
  494/494 + 5/5.
- **A sign dropped in rendering** (`$8B`'s parse): the C printed `!= 1` where the bytecode tests `!= -1`.
  That's 5 NA1 sites, among them the arms purchase's "can't afford" sentinel, and about 370 across the
  family. The simulator was "transcribed line-for-line from the C", so it inherited both bugs; it now
  imports the ROM-checked models, and its 19/19 routines still match the ROM. **A transcription of a
  derived layer carries that layer's bugs.** Point at the checked source instead.
- **Structure, the inverter** (emu-harness `3c3900e`; na1-decompiler `518a34d`). First, recon's stale flag
  was bookkeeping: the gates had re-run, but the row hadn't been marked. Re-run, unchanged. The scan
  instrumented the inverter over a real decompile (103 calls) instead of grepping the C, and the bug wasn't
  the one the revisit feared (a comparison nested in a call). It was **an already-negated condition**: the
  textual inverter flipped the comparison *inside* `!(...)`. That's right by accident for one comparison
  and wrong for an `||`: 3 NA1 sites read `A && !B` where the bytecode says `A || B` (`$82E9`
  `is_cell_clear_of_bits`; the ROM sides with the goto form). cfg_gate stayed clean throughout, since it
  checks CFG shape, not the polarity of a rewritten condition. **A gate that passes proves only what it
  checks.** The test now checks each inversion by value and plants the textual one.
- **Structure done: the attic, and a gate that reads the C** (emu-harness `f556de3`; na1-decompiler
  `79ceffd`, `7ec1152`). All 32 attic scripts were read. Two were guard ideas, and one of them guarded
  nothing: `probe-ternary-folds` ran the ROM against hand-written Python (`min`, `max`), never against
  the printed C. **A probe that compares the ROM with the human's model checks the human, not the
  decompiler.** Every gate had a blind spot for the C itself. The four bugs of this revisit and June
  (compare names, the `$8B` sign, the inverter, push-order arguments) all sat in the printed C with
  every gate green. `gates.value_probe` evaluates the printed C and requires the ROM's value; a call
  runs its callee on the ROM, so argument order counts. Both historical bugs, replanted, fail it.
- **Tooling that was never cleaned up gets re-read as if it were live.** NA1 built most of the toolset, so
  it kept every generation of it: an attic that couldn't run, a registry listing ~20 engine files that
  had moved, 23 scripts with no row at all, and a read-first file still giving the June formulas. The
  fix: a census against the disk (imports, references, a smoke run in a throwaway worktree), then
  delete what's done. Each deletion keeps a row in `RETIRED.md` with its verdict and restore commit.
  **There is no attic: keep the verdict, delete the script.** The render and site tools are left for
  the assets phase to sort.
- **Naming, first pass: count what the reader sees, not what the registry holds** (na1-decompiler
  `877e934`…`143acd1`). June's "bank 15: 135/135 named" was true in the TOML and false in the C.
  142 fixed-region names were filed under the bank that first found them, so every other bank's view
  printed `sub_XXXX`: about 1,070 call sites, and 42 bank-15 headers with no name. Moving them was a
  guarded move, not a renaming. The one `sub_XXXX` left was a real miss: native 6502 inside a
  bytecode bank, which discover had never walked (bank 2 `$8003`, a hex-grid step; 330/330 on the
  ROM). The census also found 32 named RAM addresses still printing as hex at 234 sites (the engine
  names loads, not addresses used as pointers), 191 comment mentions of retired placeholders, an
  unlabelled SRAM name table below the hot list's threshold, and only one cross-title drift row.
  **A name in the registry is not a name in the output; measure the output.**
- **A bookkeeping helper needs its own planted fault.** The roadmap's close helper anchored one item
  early, so two closing notes sat on the wrong revisits for a day while every status read correctly.
  Found only because a phase's open count moved when nothing in it had changed. The fix asserts the
  note and the status land in the same block.
- **Records as C structs, guarded by reversal** (emu-harness `f44abee`; na1-decompiler `e35b8fd`). The
  province schema had been in the profile since June, but the renderer used it only for `arg1->gold`.
  The strided form `(i * 26) + 0x7013` never got the treatment, although an engine comment said it
  did. It now renders as `province_table_live[i].morale`: 192 forms plus 216 `local->field`. The guard
  is reversal: un-rendering every form must give back the old C exactly. That caught a real side
  effect: the simplifier, which only fires on paren-free operands, started folding `!((x > 0))` once
  the operands lost their parens. The pass moved after it. **A rendering is a rename only if it
  inverts exactly.**
- **Naming leftovers, and a profile key that was already taken** (emu-harness `5d6a929`…`4fa7923`;
  na1-decompiler `a9d5eab`…`3bda016`, pushed). One-dimensional arrays render by array name, declared
  per file with the element type their shape implies. Daimyo records render as struct fields through
  their accessors (`selected_province_daimyo_record()->charisma`). 54 duplicate strings are named by
  reader instead of by address. Three June OPEN questions were answered from data, not reading: the
  "keyed daimyo" is Honganji (110 SRAM dumps, not Nobunaga as guessed), "count ≥ 8" means no human
  player is left, and a "force transfer" is a weighted average. `daimyo_table_17` holds 50 records in
  the 50-fief game, so it was renamed. Two slips: I first put the struct tables under
  `[<title>.records]`, a key bk already used, and caught it only when a bk test broke; and I committed
  once with a test failing, because the commit ran in the same command as the suite. **Grep the
  profile for a key before claiming it, and never chain a commit onto a test run.**
- **A guard that passes on an empty diff** (emu-harness `f19a0f2`; na1-decompiler `48bea76`). The
  first var-walk calibration batch (5 subs, 10 agents, ~105k tokens per sub, every verdict citing
  bytecode) was applied and passed its guard, but the C did not change. Since the engine moved in
  June, the batch regen had never passed the frame-slot names, so all 135 subs of June var-walk names
  were gone from `source/`. The pure-rename guard was satisfied by renaming nothing. Restored
  (892 names, checked per sub), and the apply tool now fails a write that changes no C. **A
  guard must also fail on nothing: assert that the intended change happened, not only that nothing
  else did.**
- **Where an agent's tokens go** (emu-harness `7748592`, `076f282`; na1-decompiler `1affc15`,
  `f99192e`). Measured over four var-walk batches of 5 subs. The agents never wandered: 2-4 tool
  calls each, a few KB read, and no verifier ever pulled a proposer back. The cost is **a ~50k
  start-up write per agent** (system prompt, tool definitions, instruction files), paid once
  however short its work is. Packing each sub's material into the prompt (Chris: "clarity of
  purpose", the same rule as briefing a person) took turns from 46 to 18 and halved the time, but
  barely moved the total. Once no agent needed tools, one proposer and one verifier could take the
  whole batch: **114k tokens instead of ~500k**, with the verifier still independent (it gets the
  bytecode packet, never the C). In the grouped batch the verifier made its first real amendments.
  **Brief agents completely, then spend agents, not turns.**
- **Bank 15's var walk, finished** (na1-decompiler `0f5fa50`). 19 batches, 109 subs, positional slots in
  the C 1,033 -> 112. Grouped batches ran 108k-121k tokens. On the same batch, high effort gave the
  same 12 names as standard, at the same tokens and 40% more time, so standard it was. The value
  was not only the names. The slot evidence exposed routine names that were wrong or
  under-described: `read_frame_timer` writes the timer and places the cursor sprite (renamed),
  `cursor_nav_loop` is a digit spinner, and a "17 or 50" daimyo count was really 17 or 53. It
  also corrected my own comment from the same afternoon. The verifier refused one reused slot and
  would not guess an unproven axis. **A var walk is also a top-down check of the routine names:
  collect what it contradicts.**
- **A fixed fossil outlives its fix** (emu-harness `a3b39e6`; na1-decompiler `e693fed`…`e48d2bd`). June's
  M3 replaced the old prototype that sent arg1..arg4 into every function, but the walk's regexes
  and the decompiler's field rendering kept `arg[1-4]` and `range(1, 5)`, so arg5 / arg6 were never
  named. Tracking that down exposed a second gap: positional mode counted a sub as done once it had
  any `[vars]` section. Nine subs, including `draw_message`, had only their far-frame slots walked,
  so they kept `arg1` for good. With per-slot tracking, bank 15 took three more batches and went
  to 9 + 11 positional uses (the refused slots). **When a fix lands, grep for the assumption it
  replaced; and "done" must be per item, not per container.**
- **Banks 14 and 1, the economy and command layer** (na1-decompiler `8d95fd8`…`dbcf77d`). 19 batches,
  104k-125k tokens each. The names now read as the game's rules: bribe = charisma + loyalty against
  the target's plus a roll; max loan = `ratio_times10_capped(town - debt, loan_rate + 10, header -
  gold)`; a tax change moves the daimyo's charisma by one. Two formulas matched yesterday's
  ROM-checked models. Coordinator checks paid off three times: a pointer to daimyo +3 is luck,
  from the schema (that map then went into the seeds); a June probe's "arg2 = skill + 30" did not
  survive the generated C; and "bank complete" was checked against what the C still prints, which
  found a section-reader bug hiding a sub. **Check "done" against the output, every time.**
- **Banks 2 and 0, and a batch size I got wrong** (na1-decompiler `1e8938a`…`708eba9`). All five code
  banks are walked. In bank 2 I passed the batch *number* where the batch *size* went, so batches grew
  from 4 to 11 subs. Nothing was lost, and the mistake measured scaling for free: 10-11 subs in a 97k
  packet came back complete, at a quarter of the per-slot cost of 4-sub batches. The renamed C then
  read as rules (the uprising roll, upkeep and desertion, the ownerless-fief auction). Two of my
  relayed formulas were wrong, though, because I wrote them from the verifier's one-line summary
  rather than the code: a comparison direction, and later the AI/human encoding. **A summary
  supports a name. A formula must be read from the C.**
- **Header statements run on entry** (emu-harness `8657242`; na1-decompiler `400513a`). Reading the
  walked C showed a loop whose second half never runs. The structurer had lifted a rotated loop's
  header into `while (C)` and moved the header's statements to the body bottom. They ran on every
  pass except the first, so in 51 loops the C read a variable before setting it. 42 of those were
  a phi's merge store and 9 were headers doing work, such as a first stat roll. cfg_gate passed all
  51, because the control flow was unchanged. value_probe cannot evaluate loops. The fix folds a
  store phi into its variable (780 phi lines down to 394, which was also the readability Chris
  wanted) and bails on any other header statement. A sibling bug: 94 stored calls were re-printed
  at their next read, so the C read as two prompts or two rolls (`60e9779`). **Name the relation
  each gate checks, and what it cannot see. Correct-but-unread C was the oracle here.**
- **The banner said DREAM** (emu-harness `3e075f8`; na1-decompiler `24cd0d4`). `titles.decompile`
  never enabled DREAM or installed its hook. Only `decompile_all` and cfg_gate did. So NA1's committed
  C had been V1-template output since the engine move, under a banner that said otherwise. Under
  DREAM, gotos fell from 1060 to 261 and loops rose from 173 to 341. A raw run also left the
  structure flag off for the rest of the process. **Assert the pipeline's mode from what the code
  reports (collect's `structurer`), not from a banner.**
- **Top-down, targeted** (na1-decompiler `bf2fcff`…`bd37529`). An exhaustive walk was estimated at
  ~6M tokens. Instead the pass covered the 73 non-leaf names below HIGH, highest call height first.
  Each came with its callers' C (+1) and its callees' notes (-1), and went to one reviewer and one
  bytecode verifier per batch. 37 of 72 were renamed, falling from 6-9 per 10 at the top to about 4
  near the bottom: names read from a routine's own body, where the callers show its role. The Riot
  event was named a loyalty collector, an auction "succession", and a bribe "attack casualties".
  Leaves need the other question (Chris): *does the name fit every caller, or only the first?* 3 of
  the 25 most-shared leaves were renamed. That made 41 renames for ~1.4M tokens. **A verifier that
  sees only renames passes a KEEP with a wrong role.** The leaf reviewer read
  `get_province_ai_state` backwards and kept the name, so no one checked; the auction's C settled
  it. Spot-check a sample of KEEPs too.

- **Assets, and a second track** (na1-decompiler `ada4ce1`…`3deb4a5`; emu-harness `7f4ddab`, `38e24a9`;
  mappy-decompiler `abb6462`). Chris split the phase: extraction stays phase 7, and what is done *with*
  the decompile (mechanics write-ups, play tools, the site) becomes a **companion track**, whose first
  gate checks the pages against the registry. Every committed render was re-run and each difference
  traced to two library changes, using the pre-change tool as the witness (a scratch copy with the old
  palette reproduced 67 fief maps byte for byte). The title screen became ROM-only: the nametable in
  the trace file is the ROM's `$A88A`. The fief-map stitches were retired. Chris: a fief map shows
  part of a territory, not the territory. The site turned out to lag its own source, and
  `lowering-atlas` moved to emu-harness, since its checking role is cfg_gate's.
- **Sound is the engine, not the format.** The library runs a title's own sound engine headless.
  The title supplies only how the game drives it: Mappy sets a trigger byte, NA1 runs a bytecode request
  and then a native NMI tick. NA1, the first title on it, matched Mesen write for write. Getting there
  exposed three VM gaps. The Python stand-in for `audio_control` never armed a voice. The emulated
  `audio_load_voice` read the pointer's high byte from the wrong slot. And `Memory` ignored MMC1
  writes, while the music driver banks in each stream byte. Mappy's outputs stayed byte-identical on
  the library. **A VM's stand-in for a syscall is not the handler:** where the effect is the output,
  run the ROM's kernel. The sound also corrected a name: `$0720` is "voice playing", the registry has it
  as "mute", and the "UI confirm" cue is a looping song.
- **The documentation gate** (`build.doccheck`) checks each `name` ($ADDR) pair a page quotes against
  the `.mlb`. On NA1's current-state pages: 113 pairs, 12 old names, 5 moved. Its first catch was my
  own edit from that morning. Accepting citations inside a routine then exposed data labels filed in the
  wrong bank. **A check written for one layer finds defects in the layer below.** Process slip: I amended
  a commit after citing its hash in two other repos; cite only pushed hashes.
- **The layout move** (na1-decompiler `8c3ff20`…`8ee1ac9`, emu-harness `03fe608`). NA1 is the first title on
  the standard layout. The check was the gates the project already had, run from a directory outside the repo:
  regen and labels byte-identical, the doc gate pair for pair, sound, round-trip, cfg_gate, and every
  committed render rerun. Three choices kept it checkable. The tools were anchored to their own file
  *before* the move, checked against the unmodified tools. The committed site was removed in its own commit,
  so all 553 renames stayed exact (R100) and each chapter's history follows its source rather than the site
  copy. And a bare Python in a clean checkout decided what Actions builds. **A generator that degrades
  silently without the ROM keeps its output committed**: the command index swallows the font error and
  returns "". The committed site turned out to publish 8 gitignored captures, and its turn-loop pages
  were four months behind their generators. **A committed build output is a second source that nothing checks.**
  Then the ROM left the repo for a per-machine **ROM store**, found by name and checked by SHA-1 (emu-harness
  `150263d`, na1-decompiler `5635a2d`). Routing all 16 readers through one resolver turned up a seventeenth
  ROM: `render-fief-truecolor` read a copy in `tools/` that nobody knew about, and the fief-map batch
  depended on it. Deleting the "duplicate" first would have broken it.
- **The standard is not NA1's** (mappy-decompiler `4034066`…`7934109`, emu-harness `fe9227e`). The same
  move on Mappy, a native NROM title with no KOEI profile, to test whether the layout was title-specific.
  It mostly held. It lacked a slot for a native title's discover tables (now `source/0-discover/`), and
  `docs/` is optional where the chapters live in another repo. Without a profile, one `tools/paths.py`
  holds every location plus the ROM's name and hash, so the move itself was an edit to one file. The
  sequence was NA1's (anchor, pure renames, paths follow, ROM store), with a baseline from a foreign cwd
  before the first edit. **The offline gates passed a broken tool; the live gate caught it.** `paths.ROM`
  shadowed `sound_verify`'s import of the ROM *bytes* under the same name, and only `sound_verify`'s Mesen
  run exercised that line. A bulk rename checks local definitions; it must also check imported names.
  The README's hash the roadmap pointed to did not exist. The dump's identity came from the chapter
  README's CRC32 and headerless SHA-1, checked against the file before its whole-file hash was adopted.
  Then Mappy's documentation gate, over chapters that live in another repo (game-annotation `6aaff5c`,
  mappy-decompiler `3f41fc4`): 16 renamed and 1 moved, now 0. **doccheck sees a name only next to its
  address.** Seven stale names per page sat bare, and a scan of backticked identifiers against the
  registry found them. An old name was mapped only where two sources agreed: the registry's git
  history gave its address, and the current entry at that address mentions the old name. Dated pages
  (ch9's June pass, the open-threads log) stay out of scope: they quote old names on purpose.
- **NA1's data revisit: the misfiled labels** (emu-harness `540702d`, na1-decompiler `d3461d3`). The
  labels doccheck found inside code were not careless filings. The decompiler named a `$8000`-`$BFFF`
  pointer only from the code's own bank, so the June walk had filed each blob under the bank that
  *reads* it, to get the name into the C. The cost was two wrong layers: the `.mlb` put the names on
  code, and bank 15's section, visible to every bank, printed them inside four other banks' listings.
  **A workaround filing points to a capability missing one layer down.** The fix went into the tool: a
  pointer passed to a banked reader is named in the bank its argument selects. Then the decompiler took
  the census itself, a better one than mine: 41 reads, a `$8000` that is four different blobs, and
  existing correct labels that the misfilings had shadowed. Mine, which checked "data inside code",
  missed misfilings that landed on another bank's data. The listings proved byte-identical, with only
  labels removed. Recon, data and naming were re-stamped on the new hash.
- **NA1's close-out without captures** (na1-decompiler `70e5f70`..`83c2d61`, 2026-10-30). Three
  lessons. **An open question can be a re-ask:** the section-record fields the refile left open had
  been in chapter 20 since June. That chapter was itself wrong on one point (the 50-fief map uses
  sections 2-8, not 0-8), and the ROM bytes settled both. **Run the engine before trusting a name's
  meaning:** the sound fix was framed as a renaming ("playing flag, not triangle mute"), but running
  the ROM's own engine showed which voice carries what. Songs play on voices 1-3, and effects on
  voice 0 duck the song's *pulse 2*, so the June chapter was wrong about the channel too. **A
  presentation rung with no generator is a stale rung waiting to happen:** the raw 6502 listings came
  from a deleted script, and the shared `cpu.m6502.disasm.render` turned out to reproduce all 16 byte
  for byte, so it now runs in the regen. Documentation also had to cover links: the chapters still
  carried 165 vault-relative footer links from before the extraction, dead on GitHub and the site. A
  link scan of the built site (202 → 0) belongs beside doccheck.
- **NA1's formulas and the one structurer** (emu-harness `8915956`, 2026-11-02). Four lessons. **A
  capture checks one point:** Give-Men, the tax direction and `pct_op` had each matched a May
  capture and were each wrong (men ≈ morale hid a missing term, a raise-only capture hid what a cut
  does, the observed drains fit the plain percentage too). Running the ROM's own routine over an edge
  grid, with a planted wrong model that must fail, split all three at once; the tool is NA1's
  `na1sim.oracle`. **A kept A/B reference becomes the default:** the template structurer stayed
  beside DREAM after the cutover as a comparison, and its flags were the module default, so three
  tools and the recorded CFG gate ran it without asking (the gate's "11 honest gotos" were the
  template's count; DREAM's is 0). The cure was removal, not a corrected default: once V2 proved
  out, Chris's point, V1 was only a version number. **A gate needs its own can-it-fail test, and
  the mutation must change something:** DREAM's equivalence relation judged ~470 subs with no test
  that it rejects anything; the first mutation suite "failed" on swaps that do not change the CFG
  (a continue after a switch whose merge is the loop header), so only CFG-changing mutations count.
  **A plant must reach the live path:** the value probe's planted inverter bug had moved into dead
  code when DREAM took over; the plant that matters is DREAM's own negation.
- **NA1's auto tasks: rules, value probe, render triage** (2026-11-04). Six lessons. **Check the code
  the sim runs, not a copy of the rule:** the rules went into the functions the strategic loop calls,
  and the sim's placeholders (a half-the-garrison revolt, an auction charging the winner's own bid)
  were evicted, so the check guards something. **Size the sample before reading a change:** 40 seeds
  showed one clan going 57% to 92% after the rules changed, and I called that too large to be noise.
  At 600 seeds, with each rule switched on and off alone, it was 75.5% to 77.7% and no clan's change
  was significant; the real change was mechanical (the old rebels could never win, so the auction
  code had never run), and a survival table could not show it. **Script the
  random draws and compare what was asked for:** with `rng_mod` scripted on both sides, the grid
  reaches every draw's edge, and logging the moduli catches a wrong `rng(n)` or a reordered draw even
  when the values agree. **A summary of the C is not the C, and the C is not evaluation order:** the
  revisit's note had the human decay as `rng(2)` on men; the ROM says `rng(skill_level)` on morale.
  And two draws in one printed expression ran right to left. **A stub that does nothing is a silent
  green:** `install_stub` intercepted only calls with arguments, so a stub on a no-argument routine
  was ignored without error, and the frame delay it should have skipped was most of an 18-minute
  run. Strict runs now raise on a truncated routine too. **A ✅ in a registry is a claim with a date:**
  running every tool found three broken since the layout move, one a quick-route, one exiting 0
  having done nothing, and a capture tool overwriting a committed asset by default.
- **NA1: an expert's shortcut through the checked sim** (2026-11-04). Three lessons. **A "tuned"
  agent is tuned to the model that built it:** the June player gave rice in Summer and developed
  town and output; Chris's shortcut (give to the peasants) tripled its income in one change. And the
  sim could not express it until gold Give, the Give's charisma and the harvest's place in the
  season were brought under the check. **Ask the player why before optimizing a habit:** I moved the
  rice gift earlier for the income marks; Chris's Summer gift keeps rice for battle, and his reason
  beat my formula. **An unreachable grid point still pays:** a stat above its cap is impossible in
  play, yet that one input exposed a value arm missing from the printed C, a bug every gate passed.
- **The printed C loses no live value** (emu-harness, 2026-11-04). Four lessons. **A whitelist of
  known shapes is a list of bugs not yet found:** the merge repairs named first ops, so each past
  value bug had added a shape and the next waited its turn. Liveness replaced the list and found 11
  subs in NA1 and 552 across the sibling titles. **Measure an effect table on the handlers, and
  check what the measurement can miss:** reads were run on the live ROM handlers, but a junk popped
  pointer aimed `POPSTORE` at ROM, the store vanished, and it scored as no read; that cost a clamp
  its floor. No gate saw it. A diff read by eye did. **A gate's own model can share the bug it
  guards:** the structure gate recorded only backward reorders, and its repair pass trusted the same
  view, so a block skipping forward passed both. Executing the printed C found it. **Name the
  size-of-job metric before quoting it:** I said a census of open merges would size the sibling
  work; it counts what stays open after the fix, not what the fix changes.
- **NA1: a player's rules beat a searched menu, nearly** (2026-11-05). Two lessons. **Check a rule's
  threshold against the source:** Chris's "under 70 loyalty" was exact (70 x 0.65 = 45.5, and 45 is
  where the revolt roll cannot fail); the sim's guard was stricter and refused safe taxes. Those
  rules took the default from about 45% to 57%, within 2 points of the best of 64 plans per fief.
  **A correct reading of now is not a policy:** the picker reads the ROM's target choice exactly and
  still lost as a standing rule, since fiefs unhunted today are hunted later. Margins did not help,
  which ruled out my first explanation. Publish that result beside the win.
  **Corrected 2026-11-06:** that test does not show this. The picker read the target but not the
  budget gate, and every board had a broken setup coin. See the next entry.
- **NA1: doubt a surprising number; the read decides whether, not how much** (2026-11-06). Chris
  doubted a 164-man Takeda. It was the ROM's rule, but checking it showed the VM's stand-in generator
  has an alternating low bit, so all seven setup coins landed alike and every survival figure came
  from boards that cannot occur. A stand-in is fine for replay and wrong for distributions. Three
  more: a static table of who *can* attack failed its check against outcomes, while the same table
  using the ROM's own target choice predicted games (92% / 31% / 15% / 0% alive by row). Buying exactly
  to a computed line lost twice, since the line is read before the neighbours move; the same read
  spending all the gold won. And "a men-first plan does nothing" meant the default already did it:
  the control (no men) cost 20-30 points. Test a plan against its absence, not against itself.

## Tensions, as resolved
1. Sibling oracles: grade after, never derive from; the derivation aims to replace the reference.
2. Agents: sequential inference by default, an agent per phase at most.
3. Who writes: the verified survivors of the bottom-up + top-down passes; a third pass only if it earns it.
4. Refuted names: mechanism or provenance names, never address keys.
5. Fix now or defer: toolset now, projects at their revisit.
6. Data walk placement: the pure lane early, provenance and analytical walks in naming.

## Open Questions
- ~~Home: manual in emu-harness beside `MIGRATION.md`, skill in the vault (like `/label-walk`)? Or both here?~~ **Resolved 2026-10-26** → [Decisions](#decisions-chris-2026-10-26): manual and tool in emu-harness, state in each project.
- ~~State: `CONTEXT.md` block (human-first) or a machine-readable file the controller updates?~~ **Resolved 2026-10-26** → [Decisions](#decisions-chris-2026-10-26): each project keeps its own roadmap of where it is.
- ~~Autonomy: advisory first (one phase per session), driving later once the phase table has proved itself?~~ **Resolved 2026-10-26** → [Decisions](#decisions-chris-2026-10-26): one project per session, sequential inference.
- ~~Is a CLI with JSON enough for Claude Code, or does the RE side want MCP from the start (claude.ai use)?~~ **Resolved 2026-10-26** → [Decisions](#decisions-chris-2026-10-26): keep it simple while trying it out.
- ~~Which existing skills does the build tool replace (`/label-walk`, `/data-walk`, `/var-walk`, `/nobunaga`)?~~ **Resolved 2026-10-26** → all four leave the vault. The walks' method is emu-harness `PHASES.md` §5 and their Workflow scripts `workflows/`, with each title's facts in its `walk-context.json` (NA1's first; the old scripts' NA1 paths had gone stale). `/nobunaga` is NA1's own tool surface, so it moved into that repo.
- Does a third naming pass, after bottom-up and top-down, add value? (2026-10-28: top-down, the
  *second* pass, did. 41 renames came from the 97 riskiest names, at about a quarter of an
  exhaustive walk's cost. The third is still untested.)
- Can a **gated inference rewrite** replace the style rules and exception list for unreadable
  structured C? In this design a model rewrites a sub and keeps its `// $addr` tags. cfg_gate
  checks the rewrite against the bytecode, and a passing rewrite is committed as an overlay that
  every regen re-checks. That keeps it rerunnable: tokens are spent once per sub, and the regen
  stays deterministic. It would be aimed at the worst subs only (goto, `while (1)` and negation
  counts), and judged for readability by blind pairwise tournament. Chris (2026-10-28): *"when
  debugging DREAM, we often took the raw C and both of us rewrote it … this kinda turned into an
  exception list, and became unwieldy. but maybe the idea is there."*
  **2026-11-04, Chris's position after the DREAM revisit:** the engine gets at least 95% of the way,
  and inference is probably the answer to the exceptions, rather than title-specific plug-ins for
  one-off improvements. His concerns stand: it can be expensive and may not be repeatable. The overlay
  design answers both if each rewrite is committed and re-checked. Candidates: the subs DREAM does not
  own (24 in NA1; multi-level breaks and shared switch cases). Not yet tested.
- Should an early breakdown (Mappy, Adventure, Utopia, M.U.L.E. inside `game-annotation`) get its own repo, as
  the KOEI titles did? Chris (2026-10-26): *"these early breakdowns did not get their own project folders, and
  this might be a mistake."* For now `status` finds them inside their monorepo.

## Tags
[reverse-engineering](../tags/reverse-engineering.md) · [methodology](../tags/methodology.md) · [agent-teams](../tags/agent-teams.md) · [claude](../tags/claude.md)
