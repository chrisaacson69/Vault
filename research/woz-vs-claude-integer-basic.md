---
status: active
created: 2026-12-25
---
# Woz vs. Claude: Integer BASIC, Fifty Years Apart
> A homebrew-6502 builder asked Claude to beat Steve Wozniak's hand-assembled Integer BASIC. On the same chip Claude's is 5.5 times faster and the size is a tie. The tie needed a machine search over code layouts; Woz had a pencil.

**Source:** ["Woz vs Claude: can AI beat a handwritten BASIC?"](<../raw/videos/2026-12-25 bounceworks-woz-vs-claude-integer-basic.md>) (Bounceworks Laboratory, 10:12), <https://www.youtube.com/watch?v=-KmxTFXQp20>
**Source (primary):** [sillycowvalley/6502BIOS](https://github.com/sillycowvalley/6502BIOS), read 2026-12-25: [`Applets/Int/Docs/Int.md`](https://github.com/sillycowvalley/6502BIOS/blob/main/Applets/Int/Docs/Int.md) and the commit messages for `Applets/Int`. The assembly was not read and the benchmarks were not rerun.
**Links:** [LEST (C64)](./gaming/lest-c64-character-mode-3d.md) · [The Cyborg Model](./cyborg-model.md) · [Oracles Are Objective Functions](./oracles-as-objective-functions.md) · [LADS](../projects/lads/README.md) · [pygone](../projects/pygone/README.md)

> **Chris:** *"i think claude did well in both tests, but props to woz for doing it so well with his limited resources."*

## The result

| | Chip | Size (bytes) | Working memory (bytes) | Speed |
|---|---|---:|---:|---:|
| Woz, 1977 ROM | 6502 | 5,157 | 480 | 1 |
| Claude, the fair fight | 6502 | 5,147 | 512 | 5.5x |
| Claude, today's chip | 65C02 | 5,011 | 512 | 5.8x |

Speed is the geometric mean of five benchmarks, counted in cycles on one emulated processor. All figures are the project's own.

## Two rounds
- **Round one** won both stated prizes, smallest and fastest, by using over 3K of tables and 65C02 instructions. A 4K Apple II had roughly 2K free, so it could not have run there.
- **Round two** set the missing constraints: Woz's chip, and his 480 bytes as the mark. Tables fell from 3,328 bytes to 512, and the speed lead barely moved.

Round one did what was asked. The memory limit was never stated, and the measure could not see it. It took a person who knew the machine to notice: *"Why the hell are our tables so enormous!?"* This is the [objective-function problem](./oracles-as-objective-functions.md) in a small, clean case.

## Where the speed comes from
- **Variables are numbered when the line is typed.** Woz looks the name up each time it is used.
- **A GOTO finds its line once.** The line's address then replaces the number inside the GOTO itself. Line numbers stop at 32767, so the top bit is free to say which of the two is stored. A modern reader would call it an inline cache. It costs 136 bytes of code, and the sieve takes 40% fewer cycles.
- **Kept from Woz:** the grammar is a table, not code.

## What the tie hides
- **The packer.** The assembler tries many thousands of code orders and keeps the smallest. Without it the 65C02 build is 5,564 bytes, 407 more than Woz's.
- **Different languages.** His has graphics, paddles and cassette; Claude's has files and pin control. The project itself calls the sizes even and claims no more.
- **Memory depends on the count.** The video gives Woz the memory prize, but the order flips twice (the sums are ours, from the project's figures):

| Counted | Woz | Claude | Smaller |
|---|---:|---:|---|
| Working memory | 480 | 512 | Woz |
| + zero page (161, about 70) | 641 | about 582 | Claude |
| + deepest stack (27, about 210) | 668 | about 792 | Woz |

## Who did what
The project credits Michael, the board's owner, with the questions that shaped round two: the table complaint, remembering only the lines jumped to, the free top bit, and having the assembler share routine endings as Woz did by eye. Claude supplied the implementation and the search. That is the same split as [LEST](./gaming/lest-c64-character-mode-3d.md), and the [cyborg model](./cyborg-model.md) again.

**The commits add what the video leaves out.** It calls Claude's entry an optimization of a version its author had "already written". That version was co-authored by Claude Opus 5.5 in a run of commits on 2026-12-14 (`2a1fe20` to `c41b8b5`), with a 12K size budget (`3057df8`). The two rounds, by Opus 5.6, were committed about 16 hours apart (`8d04cdc`, `664b480`).

**"Clean room" is weaker than it sounds.** The project says nothing was copied from the ROM or its disassembly. But a December 14 commit describes linking variable records "as Woz's did" (`38b0bb2`), so the original's internals were known in some form. A model may also have met public disassemblies in training. Neither shows copying; both mean the design was not reached blind.

## Assessment
Claude wins speed outright. Woz's is the greater feat: he had no assembler, no course in language design and nowhere to save his work at first, and the challenger still kept his central idea.

## Open Questions
- How large is Claude's 6502 build without the packer? Only the 65C02 figure is published.
- Would a layout packer run over Woz's own ROM shrink it? That would separate the design from the search, and make the size contest like for like.
- Would stating the 4K machine up front have produced round two's design on the first try?

## Tags
[6502](../tags/6502.md) · [assembly](../tags/assembly.md) · [claude](../tags/claude.md) · [code-golf](../tags/code-golf.md)
