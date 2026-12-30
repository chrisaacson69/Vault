# `projects/` — the project SDK (how to do a project)

This partition is the OS **process table**: pointer pages to the running apps (external repos), plus the
rules for building/running one. The knowledge partition (`research/`) is for *hypotheses*; this partition
is for *execution*. The lessons about **how to work with AI on a project** live here — they're the SDK,
not abstract knowledge. (Loads when working under `projects/`; from a vault-root session, read it when you
start project work. The cross-boundary essentials are already in the user-global kernel.)

`PROJECT-SDK-LOADED` — canary token, used only where the kernel has a config-load canary table. If it has none, ignore this line. Never emit from a hook.

## Projects are a package library with dependencies

A project is a **package**: a self-contained external repo with declared dependencies on other packages.
Nesting is a dependency tree, not folders:

```
projects/ → game-annotation → nes → koei → <game>      (taxonomy of apps)
            game-annotation  depends on  koei-nes (shared engine lib)  depends on  emu-harness (generic PPU)
            <game repo>      depends on  koei-nes, emu-harness
```

- **Global pointers (logical names):** the committed vault page refers to each repo by *logical name +
  GitHub URL* and the relative sibling convention `../<name>` — portable identity, never an absolute path.
- **Local resolution (per-machine):** the absolute mount is resolved via gitignored `.claude/local-paths.md`
  (the OS "device manager"). Missing entry → ask, don't guess. *This is the nested-repo solution — same as a
  package manager: logical deps in the manifest, resolved to local mounts.*
- **Shared libs are real dependencies, factored out the moment a second app needs them** (the `nes-render`
  PPU core graduated out of NA1 when Mappy needed it, then folded into `emu-harness` and was archived;
  `koei-nes` is the shared KOEI engine layer). Reuse >
  rebuild; a shared lib has exactly one home and everything points at it.

## The SDK — rules for running a project

(Universal rules — grounding, verification-independence, classify-before-method — are kernel; see user-global
`~/.claude/CLAUDE.md`. These are the *project-execution* additions. Provenance + the full lesson set: memory
`area_re_method` and `area_vault_system`.)
Memory doesn't sync between machines, so a cited note may be missing here. The rule as written stands without it.

- **Classify the problem before the method.** The architecture dictates the approach before any code is read
  (e.g. ROM RE: turn-based = walkable call tree vs real-time = data-driven dispatch). [[feedback_architecture_first_re]]
- **RE is multi-pass compilation, backwards:** scan → symbol-table → link → typecheck. A `.toml`/registry IS
  the symbol table; everything downstream points at it. Pipelines: the walks (emu-harness `PHASES.md` §5, `workflows/`; a title's `walk-context.json`).
  Before RE work, run `py -3.14 -m emu_harness status <project>` and start at the phase it marks: the first one not
  done, stale or reopened. Its gate must pass before you move on. Apply new names only if regeneration shows pure
  renames (`PHASES.md`).
- **Reuse/convert > rebuild; one source of truth.** Drift = re-derivation; the cure is point-to-artifact
  (eviction + registration are the twin janitors). Transpile weak formal languages to a grounded one to verify.
- **Single writer + verifier; coordinator holds context** and injects a curated working-set to subagents.
  Mechanical work → a script, no agents. Genuinely unknown reads → agents, each with a focused task. Keep each task small, and
  when one step feeds another, pass on the result, not the transcript. If the pieces are
  independent, run them in parallel, throttled in waves. **When the hourly usage limit is the bottleneck, run them one
  after another instead:** parallel agents hit the limit quickly, so they save little time. That is the case on
  Chris's current subscription.
- **Isolate on these triggers.** A clean context gives independence and keeps the main one uncramped. One helper
  at a time; these are not a reason to fan out.
  - **Before a finding is published** (a number, a cause or a verdict that later work will rely on): one fresh agent
    gets the claim and the raw evidence, not our conversation or reasoning, and tries to break it. Skip it when a
    deterministic check already covers the claim. Note the result beside the finding.
    For a new page in `method/` or `research/`, the commit check asks for that note, or for "not needed" and the reason.
  - **Before a long run when the work may be going in circles:** the run should take 30 minutes or more, and two or more
    background runs have started since the last commit, fresh read or real direction from Chris (a button press or a
    short "go ahead" is not real direction). One fresh agent gets the record since the current question began, plus
    Chris's earlier direction on it and the planned run. Ask only what it would do next, and say that it may start the
    run, change it or do something else. Don't share your doubts or ask if you are stuck. Show Chris its answer before
    starting. If it would hold the run, Chris decides. If it would go ahead, that isn't proof the run is right.
    Where it is installed, a hook stops the third background run until a read has finished or the run is marked short.
    It counts only messages of 25 words or more as direction, so if Chris gave a short but real one, mark the run and say so.
    [Why, and how it was tested](../method/agent-run-control.md#worked-example-catching-a-wrong-approach).
  - **When a question means reading more than about five files:** a helper reads them and returns the answer with
    file and line references. The coordinator opens the references that matter before relying on them.
  - **When the job changes, or the session starts repeating itself:** write a "next session" entry (goal, state, what
    was ruled out, first step) and start fresh. One task per session; registries make breaking cheap.
- **Name the blocker before building an expensive tool.** Say in one sentence what is stopping progress. If the tool
  wouldn't remove exactly that, don't build it yet. [[feedback_binding_constraint_depth]]
- **Derive a file's location; never hardcode it.** Scripts, hooks and skills work out where they are from their own path
  or a variable the tool provides, then check that the folder is the right one and say so if it isn't. A hardcoded path
  fails silently on the next machine. [[feedback_derive_location_never_declare]]
- **Trust what a tool does, not what its documentation says.** Before relying on its output, test it against a lower
  layer or cases with known answers. A wrong translator makes wrong results look solid.
  [[feedback_documented_vs_actual_behavior]]
- **Doubt a welcome number as hard as an unwelcome one.** Confirm a measured gain on cases that weren't used to choose
  or tune anything. Once a case has helped choose, it is a tuning case. [Why](../method/lest-testing-vs-re-rules.md#the-four-rules).
- **A reference that will grade a result never feeds it.** Keep it out of the work until the result is done. If they
  disagree, the lower artifact decides, and it may show the reference was wrong.
  [Why](../method/re-controller.md#decisions-chris-2026-10-26).
- **Label as you go is a GOAL, not cleanup** — name every address/table/var back into the registry before
  session end.
- **Zero yield is a wrong-path signal, not a call for more effort.** A search, walk or probe that keeps returning
  zero successes is evidence the *space* is wrong (a missing tool, a false assumption, a ghost), not that it needs more
  tries. Stop and re-question the premise before widening the search. [[feedback_zero_yield_wrong_path]]
- **A learned fact records its cause, or it isn't recorded.** Anything written to a persistent store (memory,
  knowledge file, registry) carries the evidence that produced it, so a bug-derived fact can be found and evicted
  later. A fact from an *ambiguous* failure (more than one candidate cause) is not written at all. Fresh sessions purge
  context, not stores. [[feedback_learned_fact_carries_cause]]
- **Findings flow BACK to the vault.** A confirmed result or reusable pattern is *harvested* up: a topic memory
  + its area index, or a `research/` page (the thesis), with the project as its dated specimen. Don't let
  knowledge die in the app repo. (Flow ops: spawn ↓ / harvest ↑ / crystallize ↑, each registering its link.)

## Adding / pointing to a project

A `projects/<name>.md` (or subfolder) page is the **pointer** (logical name + GitHub URL + `../sibling` +
one-line status). The repo itself carries its own `CLAUDE.md`/`CONTEXT.md` (its app-local rules) and should
reference this SDK + the kernel. Register new projects in `INDEX.md` (run `/vault-sync`).

### Where project content goes — the three-way split (decided 2026-07-20)

Project work generates three kinds of text, and each has exactly **one** home. Sending any of them to
`INDEX.md` is the failure mode, because the index is a **router**, not a store.

| Kind of content | Test | Home |
|---|---|---|
| **ROM/app specifics** — addresses, table layouts, per-chapter walkthroughs, formulas | *Only meaningful for this title* | **The repo** (`docs/`, `CONTEXT.md`, `ROADMAP.md`) |
| **Theses it sparked** — findings that hold beyond this title | *Would a reader of another game care?* | **`research/`**, with the project as a dated specimen |
| **Identity + status** — logical name, URL, sibling path, one-line state | *How do I find the thing?* | **The `projects/` pointer page**, and one line in `INDEX.md` |

**Chris's rule:** *"promote it to research and let the project entries just be pointers."* If content is
**just about the game**, it belongs in the repo; if it **applies more broadly**, it is research. The
pointer page never becomes a third store.

**The diagnostic that catches a violation** (found live on the NA1 entry, 2026-07-20): an INDEX entry
had grown to **6,743 bytes — four times the size of the page it pointed to** — and had gone *stale*,
listing 12 chapters while the repo had reached 17. Two smells, either of which means the router is
being used as a store:

- the **index entry is longer than its target page**, or
- the **index entry lags the canonical store**.

**Fix by eviction, not by trimming.** Before deleting anything, confirm the content exists in its
proper home (resolve the repo via `.claude/local-paths.md` and *look*), confirm the generalisable
findings were already promoted to `research/`, then replace the entry with a one-line pointer.
Trimming without that check destroys the only copy — which is exactly what a blind sweep would have
done here. *Promotion without eviction* is what created the drift in the first place.
