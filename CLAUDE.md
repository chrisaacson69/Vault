# The Vault — an OS for ideas, projects, and the discipline that ties them together

**Mental model: the vault is an OS; the tasks/projects are the apps.** This file is the OS manual —
how the vault is organized, how to navigate it, and how to use it. The vault is *not* "a knowledge
base"; the knowledge base (`research/`) is one **partition** of it, alongside the project process-table
(`projects/`), the I/O subsystem (`raw/`), and the rest. Rules live at the altitude they apply:

- **Kernel** (universal law, loads in *every* repo) → user-global `~/.claude/CLAUDE.md`: grounding + how-Chris-works. The one thing always resident.
- **Shell / OS manual** (navigate + use the vault) → *this file*. Loads when working in the vault.
- **Per-partition rules** → each section's own header / `CLAUDE.md` (e.g. `projects/CLAUDE.md` = the project SDK). Loads when working in that partition.
- **Router** → `memory/MEMORY.md` (pointers) → area indexes (recalled on relevance) → vault pages / repos (deep stores).
- **Syscalls** → the skills (`vault-sync`, `vault-ingest`, `vault-heartbeat`, …). The RE walks are not vault skills: they live in emu-harness (`PHASES.md` §5, `workflows/`), with each title's facts in its `walk-context.json`.
- **Device manager** → logical-name pointers (in `projects/`) resolved to physical mounts via per-machine `.claude/local-paths.md`.

**Self-bootstrapping invariant:** everything needed to *use and maintain* the OS is committed internally (this manual, the partition rules, the memory schema). Every piece that *necessarily* lives outside the repo — the user-global kernel, the `~/.claude/.../memory/` scheduler state, the per-machine resolver — ships with **committed instructions to recreate it from zero**: the [memory cold-start bootstrap](./notes/memory-bootstrap.md) (schema + seed templates) and the [new-machine migration runbook](./notes/new-machine-migration.md) (transfer + clone). A fresh clone is never stranded.

`VAULT-MANUAL-LOADED` — canary token, used only where the kernel has a config-load canary table. If it has none, ignore this line. Never emit from a hook.

## Grounding Discipline — Read First (non-negotiable)

Chris's #1 standing rule: **never fabricate, and never rebuild what already exists. When grounding is missing, go find it or ask — do not fill the gap with an assumption.** Fabrication has two masks; both are forbidden:

1. **Inventing a fact** instead of asking for clarity. If you're uncertain, the goal is ambiguous, or you're missing context — *ask*, or surface the gap explicitly. Do not paper over it with a confident guess. (A failed or empty tool result is not data — verify with a second tool before acting on it.)
2. **Building from scratch** instead of reusing/converting a grounded artifact that already exists. Before writing anything new (a sim, a parser, a table, a generator), check whether decompiled source, an existing tool, or a prior artifact already answers the question or can be *converted* into the answer. Reuse/convert beats rebuild — a rebuild is an *unverified* new artifact; a conversion is *cross-checked* against its source.

**Why this matters (the payoff, not just the prohibition):** every grounded artifact you reuse or mint is simultaneously a verifier (Layer 2) and a piece of the environment (Layer 3). Converting NA1's decompiled source instead of rebuilding a sim gave output that was *both* bytecode-verified and sim-verified — mutually-confirming oracles — and left behind a new standing source of truth that answers future questions by reading, not just by running. Each artifact is another way to triangulate truth, so drift has fewer places to hide.

Most of this rule cannot be enforced by a hook (there's no enforcement point for "felt uncertain"), so it lives here as a hard request — and the structural cure is to keep grounded context reachable so reuse is always the cheap, obvious path. See [The Three-Layer Method](./research/karpathy-three-layer-method.md). **The one mechanically-enforceable sub-rule IS now enforced:** a `PreToolUse` hook (`.claude/hooks/protect-raw.js`) blocks any Edit/overwrite of an existing file under `raw/` (creating new captures is still allowed), and the commit check rejects a changed or deleted capture however it was changed, shell commands included. The hook runs only where it is installed at user level ([setup](./notes/memory-bootstrap.md#1b-user-level-hooks-and-the-kernel-pointer-added-2026-12-29)) or the session started in the vault, and it doesn't see shell commands. Gitignored transcripts are covered by local fingerprints, compared at each commit; git holds no copy to restore, so never change one from the shell. raw-immutability is a *rule*, not a request.

**Reuse requires findability — protect the meta-tool.** The cure above only works if you can *find* the existing artifact, so the routing layer (the index/hierarchy) is the precondition for everything else. The discipline: keep the index in context (INDEX.md for pages, MEMORY.md for facts, project READMEs/CONTEXT for tools), and dig for specifics on demand — don't load everything. Adding capability is not "append a file": it is *integrate* — register it in the index (rules 1, 4, 5 below) and evict or supersede what it replaces, so nothing gets silently shadowed. Append-without-eviction rots the tool bank exactly the way it rots memory: the old becomes unfindable, then forgotten, then rebuilt. **Before creating or testing new tools, verify the meta-tool model still routes cleanly to what already exists.**

**Check the open questions before treating anything as new.** Reuse-over-rebuild covers *artifacts*; this is its **recall** half, and it is a separate habit. Vault pages carry `## Open Questions`, and the answers routinely arrive later from an unrelated conversation — so when a discussion produces a finding, run `py -3 tools/open-questions.py --find "…"` for a match **before** filing it as new, and when it produces a *question*, run it to check whether the vault already asked it. The derived registry is [notes/open-questions.md](./notes/open-questions.md) (regenerate with `--write`; its *possibly answered elsewhere* and *possible re-asks* sections are the two failures below, found by machine). Both failures are live and observed: a topic discussed twice and never persisted (positional goods), a page already stating a conclusion better than the source being reviewed (`productivity-pay-gap.md` on Piketty vs. Auten–Splinter), and an open question answered fifteen days later by an unrelated debate (`reading-outcome-statistics.md`’s *“is there a fifth?”*) — which was matched only because someone happened to look. Closing a question counts as a finding: mark it resolved in place (`~~question~~ **Resolved YYYY-MM-DD** → [where](…)`, the marker the tool reads) rather than leaving it to be re-asked. Chris: *“we often discuss older topics and end up either asking questions that have been asked before, or answering ones and not realizing it.”*

**External repos — resolve by logical name, never hardcode paths.** The vault is portable (committed, syncs across machines); absolute local paths are not. So committed pages refer to external repos by **logical name + GitHub URL** (portable identity) and by the **relative sibling convention** `../<name>` (works when repos are cloned side-by-side). The **absolute local path on this machine** is resolved via [`.claude/local-paths.md`](./.claude/local-paths.md) — a per-machine, gitignored resolver table. When you need an external repo's files, look its logical name up there; if it's missing, *ask* — don't guess a path. Never commit an absolute `C:\…` path into a vault page (pages go to the public site by default — and **every tracked file is public on GitHub regardless of that flag**; see the raw/ public-repo warning below).

## Operating Context & universal grounding → user-global

The universal behavioral law — **how Chris works** (structure-over-demos, quality-not-volume, reuse>rebuild, verification-independence, classify-architecture-first, symmetric-grounding, explicit-mode) and the **grounding core** — lives one tier up, in the user-global `~/.claude/CLAUDE.md`, so it loads in *every* repo (the sibling code projects, not just the vault). Provenance for each rule is in the memory area indexes (`area_user_career`, `area_re_method`, `area_vault_system`, `area_politics`). **Everything below this point is vault-*specific*** — the structure, usage, and maintenance rules that only apply when working inside the vault.

## System Design

This vault uses a folder structure with **cross-linking** to function as a knowledge network rather than a strict hierarchy. Every file can link to any other file using relative markdown links.

### Conventions

- **Links between files**: Use relative markdown links, e.g. `[Project Name](./projects/my-project.md)`
- **Tags**: Each file may include a `## Tags` section at the bottom listing relevant tags as links to tag index files, e.g. `[python](./tags/python.md)`. Tag files in `/tags/` collect reverse-links to everything with that tag.
- **Front matter**: Files use YAML frontmatter for queryable metadata, followed by the heading, summary, and links:
  ```
  ---
  status: active | paused | completed | archived
  created: YYYY-MM-DD
  ---
  # Title
  > One-line summary

  **Links:** [related item](./path/to/file.md), [another](./path/to/other.md)
  ```
  Status and Created live in YAML (queryable by Dataview). Links stay as markdown in the body (clickable, graph-visible). Tags stay in the `## Tags` section at the bottom as links to tag index files (graph-visible, queryable via `FROM [[tags/tagname]]`).

### Partitions (folders) — what each is, and where its rules live

| Partition   | Role in the OS | What goes here | Its rules |
|-------------|----------------|----------------|-----------|
| `research/` | **idea partition** — `/home` | Topics explored: spawn a hypothesis, later crystallize it. *This is the "knowledge base" — one partition, not the whole vault.* | conventions below |
| `projects/` | **process table** | Pointers to the running apps (external repos), modeled as a **package library with dependencies**. | **`projects/CLAUDE.md` — the project SDK** (how to do a project) |
| `raw/`      | **I/O subsystem** | Unprocessed source material (Web Clipper drops, PDFs, transcripts) consumed by ingestion. *Immutable — partly enforced; see "Raw Ingestion Workflow" below.* | "Raw Ingestion Workflow" below |
| `career/`   | partition, **private repo** | Its own private repo (`chrisaacson69/career`), cloned here. **Gitignored in the vault: never commit it here or link to it from a tracked page.** | — |
| `notes/`    | partition | Quick captures, standalone thoughts | conventions below |
| `tasks/`    | partition | Goals, to-do tracking, milestones | conventions below |
| `logs/`     | partition | Session logs, journals, progress entries | conventions below |
| `tags/`     | index | Auto-maintained tag index files (cross-referencing) | maintained by `vault-sync` |

### Raw Ingestion Workflow

The `raw/` folder holds unprocessed source material — Web Clipper articles, PDFs, transcripts, copied text. When asked to ingest a source:

1. **Read the raw source** and discuss key takeaways with Chris.
2. **Decide where it belongs** — new research page, addition to existing page, or note.
3. **Create or update wiki pages** — extract entities, concepts, and arguments into proper vault pages with cross-links.
4. **Update the index** — add new pages to INDEX.md.
5. **Update tag indexes** with the tools (rule 3 below).
6. **Log the ingest** — note what was processed and what pages were created/updated.

A single raw source may touch 5-15 wiki pages. The raw file itself is never modified — it's the source of truth. **This is partly enforced:** a hook blocks the edit tools and the commit check rejects changes to tracked captures (new files are allowed — that's capture). See the Grounding Discipline section above.

#### ⚠ The vault repo is PUBLIC — `raw/` is not exempt

**`published:` controls the website build. It does not control GitHub.** Pages are on the site unless they say `published: false`. Every tracked file is world-readable at `github.com/chrisaacson69/Vault` the moment it is pushed, `raw/` included, and a `published: false` page is just as public in the repo as any other. Do not read "we don't publish `raw/`" as "`raw/` is private."

`raw/.gitignore` ignores bulk media (`*.txt`, `*.srt`, PDFs…) and **tracks `*.md`**. That split is correct for the captures it was built for — a YouTube transcript stays local, its metadata goes public — and it **inverts for work-sourced material, where the metadata is the sensitive half** (class, method, stored-procedure, column and table names; internal behavior; commit hashes).

So, for anything sourced from Chris's employer or any private codebase:

- **Capture under `raw/work/`.** That whole tree is gitignored except `*.anon.md`, so real names stay on the machine by default rather than by remembering.
- **Track only an anonymized copy** — a *new* `*.anon.md` sibling. Never redact a capture in place: the original is the immutable source of truth (and the hook will refuse anyway). A redaction is a derived artifact.
- **Anonymize the vault page too.** Its `.md` file is public regardless of its `published:` flag.
- **Commit messages are public as well** — redact identifiers there, not just in file contents.
- **Before pushing new `raw/` content, look at what you staged.** `git add -A` on an unread capture is how this rule got written (2026-08-26).

Reproducibility is preserved the right way: the anonymized protocol plus the source commit pair is the recipe, and anyone who *should* be able to rerun it has repo access anyway. Stimuli that are someone else's code do not belong in a public vault.

### How Claude Should Work With This Vault

1. **Always check INDEX.md first** when looking for existing content — it's the master map.
2. **Cross-link aggressively** — when creating or updating a file, link it to related files and update their link sections too. Links and section links in pages must resolve; the commit check rejects new broken ones.
3. **Derive tag indexes; don't add back-links by hand.** Set the page's `## Tags` section, then follow steps 4 and 5 of [`/vault-sync`](./.claude/skills/vault-sync/SKILL.md), which also cover a new tag.
4. **Keep INDEX.md current** — add new files to the index when they're created, one line each: **300 characters of visible text at most**. Detail goes in the page. The commit check enforces both.
5. **Prefer updating over duplicating** — search for existing notes, *and existing tools/skills/artifacts*, before creating new ones. This is the vault-page-and-tooling instance of the Grounding Discipline above (reuse/convert beats rebuild). An addition that doesn't update the index (rule 4) is net-negative: it adds search cost without adding *findable* capability. Keep each skill to one job, and save logic you would otherwise write twice as a script.
6. **Use consistent formatting** — follow the front matter and conventions above.
7. **Log sessions when significant** — if a conversation covers substantial ground, offer to create a log entry.
8. **Keep pages lean** — overview/README pages should be ~60-80 lines of summaries and pointers. Full arguments, reading lists, and detailed analysis go in sub-pages. Point, don't dump.

### Git — commit straight to `master`, and push before you stop

Single author, no PR flow, linear history: **branches buy nothing here, so commit directly to
`master`.** Review's safeguards live elsewhere (the `raw/` hook, the INDEX drift gate, the
[commit check](./tools/README.md), which rejects only problems the commit itself adds: fix those, don't skip it,
`/vault-heartbeat`, and the derive-tools that can rebuild any generated file from the pages).

The cost is that **the vault runs on more than one machine and both commit to the same branch**, so
divergence is settled by merge with no reviewer in between. Two rules follow: **push at the end of
any session that commits** (an unpushed vault is a vault with an unowned second copy), and on
conflict **resolve by class, not file by file** — derived files (`tags/*.md`) are regenerated, never
hand-merged. Full taxonomy, regeneration sequence, and post-merge verification:
[Vault Multi-Machine Sync](./notes/vault-multi-machine-sync.md). Note that `memory/` lives outside
the repo and does **not** sync — git will not merge it and will not warn you.

### Memory subsystem — how to derive & maintain it (the OS scheduler)

The memory system routes a session to the right knowledge. **Three tiers**, in `~/.claude/projects/<vault>/memory/`:
1. **`MEMORY.md` — the GLOBAL router**, loaded every session regardless of cwd → **pointers only.** Never put content or rules here; it routes to areas + the few always-hot facts. It is over budget the moment it carries detail (the ~24 KB load cap truncates it silently).
2. **`area_*.md` — per-area indexes**, surfaced by *recall* (their `description:` frontmatter is what makes them findable). Each lists its area's findings.
3. **topic files** (`<slug>.md`) — one fact each. Their deep stores are this/other `CLAUDE.md` (rules), vault pages (knowledge), or repos (code).

**Maintenance discipline — eviction is half the job:**
- A **new finding** → a topic file + a one-line pointer in its **area index** (never in `MEMORY.md`); keep the pointer ≤ ~200 chars, with a recall-able `description`.
- A **new standing rule** → graduates UP to a `CLAUDE.md` (the user-global kernel if universal; this file or `projects/CLAUDE.md` if scoped). Rules are law, not memory.
- When detail is **promoted** to a long-term store (a repo/page), **evict** the now-redundant memory pointers and replace them with one pointer to the store (the Nobunaga collapse: 58 lines → 1). *Promotion without eviction is the drift that bloats the router.*
- When an **area index overgrows** → split it; when a **`CLAUDE.md` overgrows** → graduate sections to referenced `.md` (`@import`).
- **Placement = frequency × stability:** hot+stable → `CLAUDE.md`; warm → area index; cold/specific → topic file or vault page.
- The flow is **spawn ↓ / harvest ↑ / crystallize ↑**, each *registering its bidirectional link* (thesis ↔ dated specimen) so the down-link doesn't rot.
- `/vault-heartbeat` audits for rot, an over-cap `MEMORY.md`, and orphaned pointers.
- **Cold-start** (fresh instance, empty `~/.claude`): the on-disk location, file schema, and seed templates to author a memory subsystem from zero live in [notes/memory-bootstrap.md](./notes/memory-bootstrap.md). The discipline above is *how to maintain* it; that page is *how to first create* it.

### Presentations (Marp)

Slide decks use [Marp](https://marp.app/) — markdown-to-slides. Files with `marp: true` in YAML frontmatter are slide decks.

- **Slide separator:** `---` between slides, or use `headingDivider: 2` to auto-split on `##` headings.
- **Themes:** `default`, `gaia`, `uncover` (set via `theme:` in frontmatter).
- **Export:** `marp presentation.md --pdf` or `--pptx` or `--html` (requires Chrome/Edge).
- **Background images:** `![bg right:40%](image.jpg)` for split layouts.
- **Speaker notes:** HTML comments `<!-- note text -->`.
- **Convention:** Use standard markdown links (not wiki-links) in slides. Keep Marp files in the same folder as the research they present, or in `projects/` for project-specific decks.

Example frontmatter:
```yaml
---
marp: true
theme: gaia
paginate: true
headingDivider: 2
---
```
