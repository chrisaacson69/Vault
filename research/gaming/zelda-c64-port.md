---
status: active
created: 2026-12-24
---
# Zelda on a Stock Commodore 64: a From-Scratch Port, Watched as It Happens
> Stephen (C64 LvlUp) is rebuilding *The Legend of Zelda* (NES) for an unexpanded, NTSC Commodore 64: no AI, no ROM dumps, no ripped graphics. Six months in, by his account, most of the first dungeon plays. The two machines share a CPU family and almost nothing else, so this is a rebuild rather than a code port.

**Source:** [Ep. 1, "Can I Port The Legend of Zelda to a Commodore 64?"](<../../raw/videos/2026-12-24 c64-lvlup-ep1-can-i-port-zelda-to-c64.md>) (2026-12-11, 7:21), <https://www.youtube.com/watch?v=OM0Yyd0pTfY>
**Source:** [Ep. 2, "NES vs C64: Two 6502 8-Bit Machines"](<../../raw/videos/2026-12-24 c64-lvlup-ep2-nes-vs-c64.md>) (2026-12-19, 10:28), <https://www.youtube.com/watch?v=WQrO_fFClco>
**Links:** [LEST](./lest-c64-character-mode-3d.md) (the same machine, with AI) · [Zelda1-decompiler](../../projects/game-annotation/zelda1/README.md) · [An AI Speedruns NES Zelda](./zelda-ai-speedrun-harness.md) · [NA1 on SNES, compiled native](./na1-snes-native-port.md) · [KOEI's portable VM](./koei-snes-portable-vm.md) · [NES PPU reference](../nes/ppu-reference.md)

*Read from the captions only; the footage was not reviewed. Status claims are the author's.*

## The project
- **Goal:** first quest, start to Ganon, on a 1982-stock C64 (no REU, no EasyFlash, no accelerator), as close to the original as the machine allows. A PAL version may follow.
- **Why no AI:** he wants the journey, not just the result. *"Typing a prompt isn't a challenge."*
- **Working (Dungeon 1):** all rooms except the bow basement; Link's movement, sword and collision; every enemy but the boss; damage both ways; pickups; the dungeon music.
- **Not yet:** the boss, a clean sub-screen (it is buggy), and any mention of the overworld.
- **Size:** about 7,000 lines of assembly; builds about 32K, some of it padding.

## Why not port the code
He grants that the 6502 code could be carried over, then rejects it: graphics and sound differ too much. The closest precedent is ZeroPaige's *Super Mario Bros.* for the C64 (2019, about seven years' work). Reviewers praised its fidelity and noted [occasional slowdown when the screen gets busy](https://dfarq.homeip.net/super-mario-bros-commodore-64-version/).

| | NES | C64 (NTSC) | Effect on the port |
|---|---|---|---|
| CPU clock | 1.79 MHz | 1.023 MHz | About 57% of the speed, before the VIC-II takes cycles. **Neither video mentions this.** |
| Play area | 256×176 (32×22 tiles) | 320×200 (40×25 characters) | It **fits**: 8 columns and 3 rows are left over for status |
| Pixels, 4-color tiles | 8×8 | 4×8 (multicolor) | Horizontal detail is halved |
| Sprites | 64, 8 per scanline, 8 px wide | 8 per scanline, 24×21 (12×21 multicolor) | A closer match than "64 vs 8" |
| Sprite color | 4 palettes of 3 colors | 1 own color + 2 shared by all | The larger loss |
| Sound | 4 voices + samples | 3 voices (SID) | One voice short |
| Buttons | A, B, Start, Select | 1 fire button | B, Start and Select move to the keyboard |

**Where this page differs from the video.** Episode 2 compares whole screens (152×200 against 256×224) and concludes the NES has far more room. Zelda's *play area* is the number that matters, and it fits the C64's character grid. The game also scrolls only between screens, so the C64's scrolling penalty is occasional. The omitted clock speed is the harder limit.

**One technical slip in episode 2:** it implies that incrementing past 255 sets a carry flag. On the 6502, `INC`/`INX`/`INY` change only the zero and negative flags.

## Chris's read
> *"The approach is fine, and there is a good point that a direct port would be difficult due to the differences in hardware, so what he is doing is fine. I wouldn't mind a graphics transfer: he could at the very least use it as source to translate into a format that works better for his needs, but it is fine if he hand draws it all too. It will be an interesting journey."*

**What a graphics transfer would involve.** Both formats use two bits per pixel, but an NES tile is 8 pixels wide and a multicolor character is 4. A converter therefore has to drop half the columns and remap the palettes, and the result would still need hand cleanup. The ROM art would be a *source to translate from*, which is reuse/convert over rebuild. His rule forbids it by choice, not for a technical reason.

## Three ways to move a game (synthesis)
1. **Carry the code**, replace the hardware layer: possible here because the CPUs match, and the option he turns down. (Whether the *Super Mario Bros.* port worked this way was not checked.)
2. **Carry the source or the VM:** KOEI recompiled NA1's C for the SNES, and moved its other titles on a [portable bytecode VM](./koei-snes-portable-vm.md). This needs a high-level source.
3. **Carry only the behavior:** this project. It is the most work and the hardest to check, because nothing says when a behavior is *right*.

The third has no oracle of its own. "Clean room" normally means one team writes a specification from the original and another builds from it; here one person does both by observation, so "from scratch" is the more accurate label. A written behavior spec would supply the missing check. [Zelda1-decompiler](../../projects/game-annotation/zelda1/README.md) could supply part of one: its 128 overworld screens are already verified against the ROM.

## Risks to watch
- **Speed in crowded rooms**, given the clock gap. He has not reported performance.
- **Memory:** the engine and one dungeon take about 32K of 64K. The rest of the game probably has to load from disk. The original was itself a Famicom Disk System release (1986).
- **The overworld:** 128 screens, more varied than dungeon rooms.
- **Takedown:** Nintendo [sent copyright notices](https://torrentfreak.com/nintendo-targets-amazing-c64-port-of-super-mario-bros-after-7-years-development-190423/) over the *Super Mario Bros.* port. Redrawing the art by hand does not make the characters or name his.

## Where the numbers come from
- Play area: [aldonunez's disassembly](https://github.com/aldonunez/zelda1-disassembly), `Z_05.asm` ("Each column is $16 tiles"; columns run to $20).
- NES figures: [PPU reference](../nes/ppu-reference.md) and [NES overview](../nes/README.md).
- C64 clock: [Wikipedia](https://en.wikipedia.org/wiki/Commodore_64). Sprites: [C64-Wiki](https://www.c64-wiki.com/wiki/Sprite).
- Sound and controls: episode 2. The 6502 flag behavior and the conversion estimate are from general knowledge, not checked against a cited source.

## Open Questions
- Where do his enemy behavior, drop rates and damage values come from, if not the ROM? Episode 3 (tools and reference material) should say.
- Does the port hold full speed in a crowded dungeon room on stock hardware?
- How much of the ROM's tile art survives an automatic conversion to C64 multicolor?

## Tags
[nes](../../tags/nes.md) · [6502](../../tags/6502.md) · [assembly](../../tags/assembly.md) · [games](../../tags/games.md)
