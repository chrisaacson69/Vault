---
status: active
created: 2026-12-24
---
# LEST: Full-Screen 3D on a C64, Typed Instead of Drawn
> Jonathan Field's first-person game runs full-screen on a stock Commodore 64 by never drawing a pixel: each frame is 1,000 character codes from a font made of wall edges. The assembly was written with Claude, and the public history shows how the work was divided.

**Source:** ["This Commodore 64 Game Shouldn't Be Possible"](<../../raw/videos/2026-12-24 koda-lest-c64-game-shouldnt-be-possible.md>) (Koda, 2026-12-07, 22:52), <https://www.youtube.com/watch?v=HsqAYqMKlyw>
**Source (primary):** [needlestack/lest-c64](https://github.com/needlestack/lest-c64), read 2026-12-24: README, `docs/RENDERING.md`, `docs/MERGING.md`, part of `docs/TESTING.md`, and a search of all 852 commit messages (`history-main` + `main`). The code was not run.
**Links:** [Woz vs. Claude](../woz-vs-claude-integer-basic.md) · [LEST's testing rules vs. our RE rules](../../method/lest-testing-vs-re-rules.md) · [Arithmetic Scarcity and the 3D Problem](./arithmetic-scarcity-3d.md) · [Elite (NES)](../../projects/game-annotation/elite/README.md) · [The Cyborg Model](../cyborg-model.md) · [Zelda on a stock C64](./zelda-c64-port.md) · [Oracles Are Objective Functions](../oracles-as-objective-functions.md)

## How it works
- **The budget:** about 1.02 million cycles a second at 15 frames a second is about 68,000 cycles a frame, or two per pixel. Filling a bitmap is ruled out.
- **Character codes as framebuffer:** the screen is 40×25 codes. Each code picks a 4×8 tile showing a piece of wall edge, so one byte sets 32 pixels.
- **Choosing the font:** 658 possible edge shapes fell to 234 once unreachable slopes were dropped and the lower half was mirrored. Later the set was fitted to a 2-million-position scan.
- **The mirror:** only the top 13 rows are computed. A mid-screen interrupt swaps in an upside-down copy of the font.
- **Few rays:** rays look only for wall corners, starting from where last frame's corners should now be. The heights between corners are interpolated.
- **Skip what didn't change:** a run cache leaves alone any part of a column that is already right.
- **Tables for arithmetic:** nearly 19K of the 47K image is precomputed answers (video's figure).
- **Speed:** the game's page claims about 15 frames a second. The video cites the developer's emulator tests: 13-24 walking, 25-41 turning.

## The reverse of Elite
> **Chris:** *"I also immediately thought of the Elite port to NES, this is actually the reverse!"* He adds that 3D wireframe games existed on machines as small as the TI-99/4A, and that what is interesting here is using character mode as it was intended.

| | [Elite (NES)](../../projects/game-annotation/elite/README.md) | LEST (C64) |
|---|---|---|
| Tile shapes | Rewritten every frame | Fixed in advance |
| What acts as the framebuffer | The pattern table | The character codes |
| Suits | Thin lines anywhere | Large filled areas |

Wireframe pays only for the pixels along its lines, which is why weak machines could do it. Solid walls pay for *area*, and character mode makes area cheap. "Shouldn't be possible" is the video's framing. Its own text notes earlier C64 3D games; the new part is full screen, 160×200 and a playable rate together.

**In the [four strategies](./arithmetic-scarcity-3d.md):** strategy 3 (constrain the world: grid walls, one height, a symmetric view, no stairs) blended with strategy 4 (precompute). It is an open-source, documented example of strategy 3, whose Wolfenstein/Doom entry is still a stub.

**A data point for the log-table question.** LEST tried Elite-style log tables against its quarter-square multiply. They saved 910 of about 93,000 cycles a frame, needed four tables and about 200 lines, and were very slightly less accurate (`85ba2e3`). The commit found no argument left for keeping them.

## A cyborg design
> **Chris:** *"This was a very 'cyborg' design. The author found plenty of tricks to help compress the game and make it smaller, and then relied on inference to implement."*

The history supports the cyborg reading, with a blurrier split than idea versus implementation. In this repo "the user" means Field.

| Credited to Field | No credit to him in the commit |
|---|---|
| The run cache was all-or-nothing: *"The user's point, and it was right"* (`ab086c3`) | The 658 → 234 font analysis (`c3c1b5a`) |
| Hiding objects by color bit pair, not by whole cell (`ae841c3`) | Seeding rays from last frame's corners (`a790d6d`, `957d366`) |
| Merging wall lines closer than four columns: *"the user's insight"* (`6f012ed`) | The unrolled fill chains (`524d551`) |
| No test exercised the corner prediction's movement term (`56788b9`) | |

**Limits of this evidence:** Claude wrote most of the messages, so a missing credit does not prove the idea was Claude's. The history also opens on 2026-08-07 with a character-mode engine already running, so the origin of the central idea is not recorded there. The video credits Field with it.

The pattern: Field supplied the goal, the eye and the questions; Claude supplied measurement and volume; the tests settled disagreements. That is the [cyborg model](../cyborg-model.md) with a referee.

**The contrast with [Zelda on the C64](./zelda-c64-port.md):** Stephen refuses AI because the struggle is the point. Field, told that C64 work is meant to be slow and painful, answered (per the video): *"does it help if I reveal that the development was slow and painful?"*

## The "wrong sum" story, corrected
The video's best anecdote is that removing a correction step made the picture *more* accurate, 914 wrong pixels down to 884. The commit (`6107793`) does say that, and gives a mechanism: two biases partly cancel.

**The project later withdrew the accuracy claim.** The next change moved the count again, 884 to 866, and was first reported as an improvement too. Replaying 217,600 rays against exact arithmetic showed it was marginally *worse*. The correction (`85ba2e3`, the same day) reads: *"The borrow drop's 30 was correctly called luck when it appeared; I failed to apply the same scepticism to a number that flattered a change I had just built."*

The speed gain was real; the accuracy gain was luck: of the six test views, all 30 pixels came from one. The video tells the first half only. This is [symmetric grounding](../../method/lest-testing-vs-re-rules.md) in one commit: every fact in the anecdote is true, and it is still not the whole truth.

## Open Questions
- Would LEST's source serve as the grounded strategy-3 specimen the [3D hub](./arithmetic-scarcity-3d.md) lacks, ahead of walking Doom?
- Did the TI-99/4A's TMS9900 have hardware multiply and divide? The hub lists none on the 8-bit CPUs; a 16-bit home machine with both would be a new row. Believed yes, but not confirmed in a primary source here.
- Will C64 demo coders beat the renderer? Outside contributions were already merged by 2026-12-17.

## Tags
[6502](../../tags/6502.md) · [assembly](../../tags/assembly.md) · [games](../../tags/games.md) · [game-design](../../tags/game-design.md) · [agents](../../tags/agents.md)
