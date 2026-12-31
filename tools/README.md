# tools/

Deterministic generators & audit gates for the vault — the **derive** half of
[method/author-web-derive-hierarchy.md](../method/author-web-derive-hierarchy.md):
keep the vault write-optimized (a web of forward links), and let tools derive the
read-optimized checks instead of auditing by hand.

Most of what follows maintains the vault itself. One exception is noted as such:
**`risk-battle-odds.py`**, **`negative-gearing-leverage.py`**, **`catan-board-supply.py`** and **`catan-game-align.py`** are *research* tools backing specific pages, kept here
because it is the same kind of artifact — a deterministic generator whose output is
checkable — and because a solver that lives next to its page cannot go unfindable.

**Consumers — the skills that must run these rather than re-implement them:**
[`/vault-heartbeat`](../.claude/skills/vault-heartbeat/SKILL.md) (its whole structural pass is
`vault-graph` + `vault-tagindex` + `tag-counts` + `open-questions`) and [`/vault-sync`](../.claude/skills/vault-sync/SKILL.md)
(step 4 → `tag-counts.py`). *Registered 2026-08-26, after a heartbeat hand-rolled its own broken-link
and tag checkers because nothing routed it here — the index existed, the pointer to it didn't.
Unfindable capability gets rebuilt; that is what the pointer is for.*

## vault-graph.py — the derive-the-ledger audit gate

Scans the markdown link graph and reports:

- **[HARD] broken links** — a link whose target file/dir doesn't exist.
- **[HARD] ledger non-reciprocity** — a page's `...ledger...` section names an in-vault
  specimen that doesn't link back (the two-way-ledger check, by machine). Keys on the
  convention that thesis pages list specimens under a heading containing "ledger"
  (e.g. `## Evidence ledger`, `## Downward ledger`). Links to/from `method/` pages are
  treated as methodology references, not specimen edges.
- **[warn] orphans** — research/method/notes pages with no inbound link.

```
py -3 tools/vault-graph.py
```

Exit 0 = no HARD violations (usable as a pre-commit gate); 1 = violations.

**First run (2026-06-08):** ledger reciprocity **CLEAN (0)** — validates the
specimen↔thesis reorg deterministically. Surfaced **178 broken links**, mostly tag/INDEX
deep-links to `game-annotation/*` and `pygone/*` subpages that were extracted to standalone
repos (the repo-extraction seam-breaker at scale) — the baseline to clean before wiring
this as a *blocking* gate.

## commit-check.py — the commit check (keep new debt out)

Compares the vault before and after a commit and rejects only what the commit makes **worse**: a new dead
link (including links other pages lose when a page is moved or deleted), a link to a `#section` its page
doesn't have (including links lost when a heading is renamed), a page with no INDEX.md entry, an
INDEX.md entry over 300 visible characters that is new or got longer, an existing capture under `raw/`
that was changed or deleted, or a new `method/` or `research/` page with no fresh-reader note. Existing debt is never reported,
so it can block without a cleanup first. `vault-graph.py` stays the full audit.

```
py -3 tools/commit-check.py                    # staged changes; .githooks/pre-commit runs this
py -3 tools/commit-check.py <before> <after>   # any two commits
git config core.hooksPath .githooks            # enable in a clone (session-context.sh does it too)
```

**Replayed on the 120 commits to 2026-12-28:** 24 would have been stopped, all for over-long index
entries; none for links or missing entries. INDEX.md bloat was the live leak.

**Section links, replayed on all 1,006 non-merge commits:** 17 added links to missing sections; most of those
links stayed broken until 2026-12-28. Section names follow GitHub's rule in two places that must agree:
`slug` here (from markdown) and in `_includes/site-links.js` (from HTML). They matched on all 6,731 site headings.

**Captures (added 2026-12-29).** The `raw/` hook sees only the edit and write tools, and [doesn't run in every session](../method/process-map.md#what-it-shows); this looks at the result, so
a shell command is caught too. New captures pass, as do moves that keep the content and captures taken out of git
but kept on disk. `raw/output/` and dotfiles are not judged. Planted
faults in a clone: 5 of 5 rejected, 4 of 4 legitimate changes passed. Replayed on the 59 non-merge commits touching
`raw/`: none edited a capture in place; 4 are flagged for removing or moving files, all deliberate. Removing one
is Chris's call, with `git commit --no-verify`.

**Offline captures (added 2026-12-29).** Git can't compare the captures it ignores, mostly transcripts. The first commit
that sees one stores its SHA-256 fingerprint in `.git/raw-fingerprints`, and later commits reject a change or deletion.
The list is per clone and never pushed: names under `raw/work/` stay private, and a transcript fetched again on another
machine may differ slightly. Moves that keep the content pass. A fingerprint is dropped only once
another one, or a commit already made, protects the content. **Limits:** it can't vouch for anything before the first
fingerprint, it notices at the next commit and not at the edit, it can't restore the file, and it doesn't see other git
repos inside `raw/` or paths over about 260 characters on Windows. If Chris means to change or remove one,
`py -3 tools/commit-check.py --forget "<path>"`. Planted cases in a clone: 32 of 32 right. A second agent broke the first
version in several ordinary ways, such as a rejected commit dropping a fingerprint; those are now among the cases.

**Fresh-reader note (added 2026-12-29).** A new page in `method/` or `research/` (READMEs aside) must say whether a
fresh agent tried to break it, as the [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project) asks before a finding is published:
`**Fresh-reader check, <date>:** <result>`, or `**Fresh-reader check:** not needed, <reason>`. **It shows the question
was answered, not that the check was done well,** and it doesn't notice new findings on an old page. Planted cases in a
clone: 18 of 18 right. Replayed on 350 commits since 2026-10-01, it would have asked about 62 pages, about five a week.
If "not needed" turns up on pages that do state findings, the check has become a formality.

## setup-hooks.py — install and test the hooks on a computer

`~/.claude` doesn't sync, so each computer needs the vault's three hooks installed once: `protect-raw.js`,
`fresh-read.js` and `check-index-drift.js`. This does it, repairs entries left by an old vault path, turns on the
commit check, and feeds each hook one case it must catch and one it must leave alone.

```
py -3 tools/setup-hooks.py            # install or repair, then test
py -3 tools/setup-hooks.py --check    # test only; exit 1 if anything is missing or broken
```

Other settings and hooks are kept, and the old file is copied first. It stops without touching anything if the
settings file isn't valid JSON. **It can't show that Claude Code calls the hooks;** that takes a
[live test](../notes/memory-bootstrap.md#1b-user-level-hooks-and-the-kernel-pointer-added-2026-12-29). It reports a missing kernel pointer but doesn't add it. Tested 2026-12-29 on Windows only, with
throwaway settings: 18 cases, plus 6 deliberately broken hooks, all caught.

## vault-fix-links.py — repair broken links by unique-basename match

Most broken links are path-depth bugs or moved files where the target still exists under the
same filename. For each broken link, if exactly ONE vault `.md` file has that basename, rewrite
to the correct relative path (preserving `#anchors`); no-match or ambiguous (e.g. `README.md`)
targets are reported, never guessed.

```
py -3 tools/vault-fix-links.py            # dry-run
py -3 tools/vault-fix-links.py --write    # apply
```

First run (2026-06-08): auto-fixed **96** of the baseline's broken links (the whole
`history-of-philosophy` `../../../tags/` depth bug + moved-file paths). The ~20 it left were
genuine decisions — extracted-repo deep-links (redirected to the `game-annotation` stub),
missing tag files (created), and intentional doc placeholders. Combined with manual mop-up,
the baseline went **178 → 0 broken links**. (A greedy manual substring edit during mop-up
re-broke 5 valid links — and `vault-graph.py` caught it immediately. The gate works.)

**Fixed 2026-08-26 — two false-positive bugs.** (1) Link targets were resolved on disk *without*
percent-decoding, so any legitimate `%20` path reported `[missing]` — every link into `raw/`
(whose filenames carry spaces) was a standing false positive, including ones on published pages.
(2) `raw/` was excluded from the basename candidate index as well as from scanning, so a broken
link *into* raw could never be matched. Now split: `EXCLUDE` still means never-scanned and
never-rewritten (raw is immutable), while `INDEX_ONLY` re-admits raw's `.md` files as link
*targets*. Emitted replacements re-encode spaces as `%20` to match vault convention. This cleared
5 false positives; the 4 that remain are genuine doc placeholders. Noted because
[AI as a Cognitive Tool](../research/ai-as-cognitive-tool.md) cites this very checker as its
worked example of a verification layer that silently degraded — it had degraded again.

## vault-tagindex.py — regenerate the tag reverse-indexes (the "derive indexes" half)

Source of truth = each page's `## Tags` section (which links to `../tags/<tag>.md`); this
derives the reverse index. CONSERVATIVE — it does **not** clobber curated descriptions:
**prunes** entries whose target no longer exists (repo-extraction casualties), **adds** pages
that tag X but aren't listed (with the page's own `>` one-liner), and **keeps** existing valid
entries verbatim. Preserves each tag file's header.

```
py -3 tools/vault-tagindex.py            # dry-run summary (-N broken, +N new per file)
py -3 tools/vault-tagindex.py --write    # apply
```

First apply (2026-06-08): 41 tag files reconciled — broken links **178 → 117**, ~200 missing
memberships added (`+48 philosophy`, `+29 morality`, …, the hand-maintained index's rot). The
remaining 117 broken links are non-tag (INDEX deep-links, a few wrong-path bugs) — a separate pass.

## open-questions.py — the open-questions registry (the recall half of reuse-over-rebuild)

Derives [notes/open-questions.md](../notes/open-questions.md) from every page's `## Open Questions`
section, so a question can be matched against the vault by a tool rather than by remembering to grep.
Fixes the failure named in [Vault/CLAUDE.md](../CLAUDE.md), *Check the open questions*. Modelled on
REA's `record_unknown` ([REA candidate tool](../research/reverse-engineering/rea-candidate-tool.md)), but
**derived**: the pages stay the source of truth and the registry is a pure function of them.

- **Status comes from the existing marker.** `~~question~~ note` or a leading ✅ = resolved; anything
  else is open, including "MOSTLY RESOLVED". Links in the note = *resolved by*; first date = when.
- **A re-ask is fixed by a pointer, not a strike.** Keep the question at one home; replace the other
  copy with `- ↪ **label** → [home](…)`. A ↪ item counts as *moved*: neither open nor paired. (Striking
  it would re-flag the pair as *possibly answered elsewhere*.) Two items that already link to each
  other's page never pair; the link is the fix.
- **ID** = 6 hex of the question text with markup stripped, so striking it through keeps the ID. No
  revision counter (REA needs one for a live multi-writer store; git is ours). No *contradicted-by*
  field: nothing on the pages marks it, so it would be a guess.
- **Report:** *possibly answered elsewhere* (open question worded like one resolved on another page),
  *possible re-asks* (two open questions on different pages, Jaccard ≥ 0.3), *marker drift* (says
  RESOLVED but isn't struck), and resolved-without-link. It reports these; it never edits a page.
- **`--find`** ranks every question (open and resolved, plus note and page title) against a new finding,
  IDF-weighted. Deciding whether the finding *answers* one is inference; this narrows it to ten lines.

```
py -3 tools/open-questions.py                 # report; exit 1 if the registry is stale
py -3 tools/open-questions.py --write         # regenerate notes/open-questions.md
py -3 tools/open-questions.py --find "TEXT"   # run before filing a finding or question as new
```

**First run (2026-10-16):** 1,032 questions on 217 pages (981 open, 51 resolved); 2 possibly answered
elsewhere, 15 possible re-asks, 5 marker drifts, 19 resolved without a link. The top *answered
elsewhere* hit is real: the multimodal-grounding question resolved on
[LLM Grounding Problem](../research/llm-grounding-problem.md) on 2026-09-16 is still open on
[Cognitive vs. Motor](../research/cognitive-vs-motor.md). `--find "is there a fifth"` ranks
`reading-outcome-statistics.md`'s question first, the match CLAUDE.md says was found only by luck.
**First triage (2026-10-16, with Chris):** both *answered elsewhere* hits resolved, the 5 drifts
converted, and 9 re-asks given one home each, which added the ↪ and cross-link rules above. The 3 that
remain (insurance/scope-confusion ×2, zappatic part 1/6) are false positives and were left on purpose.

## negative-gearing-leverage.py — landlord's edge: tax or loan? (research, not a vault gate)

Backs [research/economics/subsidized-bidding.md](../research/economics/subsidized-bidding.md). Rebuilds Veritasium's
house-vs-shares example, then gives the share buyer the same loan. `--check` runs five tests, including the video's own 55% gap.

## risk-battle-odds.py — exact Risk battle odds (research solver, not a vault gate)

Backs [research/gaming/risk-attrition-odds.md](../research/gaming/risk-attrition-odds.md).
Solves a Risk battle fought to the death as an **absorbing Markov chain** — exact, no
simulation — returning P(win), the full survivor distribution, percentiles, and the
closed-form mean/spread.

```
py -3 tools/risk-battle-odds.py 299 300 --stack --observed 54   # a real battle, scored
py -3 tools/risk-battle-odds.py 298 300 --reduced               # show what the reduction trims
py -3 tools/risk-battle-odds.py --selftest                      # exit 0 = clean
```

**Two engines, deliberately.** `solve()` is a forward sweep over the whole `(a,d)` grid;
`reduced()` exploits the fact that a 3-vs-2 round kills *exactly* two armies (so `a+d`
parity is invariant and the bulk is a 1-D IID walk) and solves the `a≤2 or d≤1` boundary
shell separately. They are structurally independent, so `--selftest` **cross-checks them
against each other on every run** — plus the per-round dice table against the published
Risk odds, and the martingale identity behind the closed form. That mutual check is the
point: the reduction is not faster (both are O(A·D)/2), it is a second oracle.

## catan-board-supply.py — a Catan board read as an economy (research tool, not a vault gate)

Backs [research/gaming/sim-channels/catan.md](../research/gaming/sim-channels/catan.md#reading-the-board-as-an-economy-chris).
Counts each resource's pip supply on a base-Catan board and prices each build's recipe by
that scarcity (1.0 per card on a perfectly even board). Board supply only, not what a player
captures; linear, with no ports, trading or robber.

```
py -3 tools/catan-board-supply.py --sample 200000   # distribution over random boards
py -3 tools/catan-board-supply.py --board "wood=6,9,10,3 brick=8,4,11 sheep=5,12,9,6 wheat=8,5,10,3 ore=4,11,2"
py -3 tools/catan-board-supply.py --selftest        # exit 0 = clean
```

## catan-game-align.py — does the winner's path match what the board made cheap? (research tool)

Reads hand-transcribed expert games (`raw/datasets/catan-expert/*.json`, format in `TEMPLATE.json`),
prices each full board with `catan-board-supply.py` (imported, not re-implemented), and compares
the board's tilt (cities cheap or dear) with each player's path from their final VP breakdown.
The control is aligned-vs-unaligned win rate among players facing the *same* board. Records sit
under `raw/`, so they are immutable once written: a correction goes in a new file.

```
py -3 tools/catan-game-align.py raw/datasets/catan-expert/
py -3 tools/catan-game-align.py --selftest
```

## cook-county-rail-deaths.py — how the Cook County ME classifies train deaths (research query, not a vault gate)

Like `risk-battle-odds.py`, a *research* tool kept next to the pages it backs ([Reading Outcome Statistics #3](../research/philosophy/epistemology/reading-outcome-statistics.md), [Mens Rea § Manner of death](../research/philosophy/morality/legal-theory/mens-rea.md)), so the published numbers can be re-derived. It queries the county's open Medical Examiner Case Archive (Socrata `cjeq-bs86`) and prints rail deaths by year and manner, the ethanol subset, and a case list for one city.

- **Two definitions, both printed:** the office's own *train* tag, and whole-word `TRAIN(S)` in the cause fields *or* the tag. The tag was applied unevenly in 2015–16, which fakes a post-2016 drop in the suicide share, so read the text definition.
- **Pitfalls it encodes:** a substring match picks up `RESTRAINT`/`STRAIN`, and SoQL's three-valued logic makes `NOT (x LIKE ...)` silently drop NULL rows. The second one caught the first ad-hoc query; see [The SQL Argument](../research/philosophy/logic-and-math/the-sql-argument.md).

```
py -3 tools/cook-county-rail-deaths.py [--city "DES PLAINES"]
```

**First run (2026-09-29):** 472 rail deaths from 2014 to September 2026, 219 suicide and 219 accident. The ethanol subset was 10 of 10 accident. Des Plaines had 12 cases, and all five at the station address were suicide.

## vault-backlinks.py — materialize backlinks (the "emit backlinks" half) — BUILT, not applied

Derives the reverse walk and writes it into a marked, auto-generated `## Backlinks` block at the
bottom of each `research/`/`notes/`/`method/` page. Idempotent. Held back by default: a dry-run
shows it would touch **193 pages**, it duplicates Obsidian's native backlinks pane, and it pushes
against the vault's "keep pages lean" rule — so it's an on-demand tool, not an always-run gate.

```
py -3 tools/vault-backlinks.py            # dry-run summary
py -3 tools/vault-backlinks.py --write    # apply (193 pages)
```

## split-reaction.py — separate a reaction video's commentator from the video it plays

Given a reaction capture and the original video's capture, aligns the two word
sequences (`difflib`, autojunk off) and labels every stretch of the reaction as
`VIDEO @<original timestamps>` or the commentator. ASR slips inside a played passage are
absorbed; rewinds are caught by re-matching each commentary stretch against the whole
original. Prints coverage (how much of the original was played, how much of the reaction
is commentary). Known limit: a commentator quoting ≥ `--min-run` words aloud reads as
VIDEO.

```
py -3 tools/split-reaction.py REACTION ORIGINAL --speaker NAME [--out PATH]
py -3 tools/split-reaction.py --selftest
```

The output is derived and regenerable, so it is not committed. **First use (2026-11-08):**
DandyDrew reacting to Perfect Play's Catan video. 98.0% of the original was played and
47.4% of the reaction is commentary, in 16 commentary segments. Feeds
[sim-channels/catan.md](../research/gaming/sim-channels/catan.md).
