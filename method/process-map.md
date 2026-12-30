---
status: active
created: 2026-12-29
---
# Process Map: Every Rule, and What Enforces It
> The rules for how an AI works here, sorted by the job each serves, with the strongest thing that enforces it today. Most are only written down, and one guard we counted on wasn't running.

**Links:** [How the Vault Works](./how-the-vault-works.md) (the overview) · [Running an Agent: Five Jobs and a Harness](./agent-run-control.md) (the five jobs and the four strengths) · [Method](./README.md) · [What Keeps Coming Up](./lessons-across-projects.md) · [The Anchor Method](./anchor-method.md) · [The RE Build Tool](./re-controller.md) · [Vault manual](../CLAUDE.md) · [Project SDK](../projects/CLAUDE.md)

Chris: the vault "seems a bit scattered and it seems hard to make sure we are following the process each time." This page is the inventory. **It holds pointers, not rules:** the linked home is the rule, and a change goes there.

## How to read it
- **Tell:** written only. **Show:** a template, example or skill step walks you through it. **Check:** code inspects the result. **Block:** code refuses the action.
- **Auto** means the check runs by itself. **By hand** means someone has to start it.
- **Loads** says when a session sees the rule: *always* (kernel), *vault*, *projects* (that folder's `CLAUDE.md`), *skill* (while it runs), or *opened* (only if someone opens the page; none at present). Where a row lists two homes, the first is what a session sees and the second is the detail.

## What it shows
- **45 rules: 17 tell, 14 show, 10 check, 4 block.** Of the 10 checks, 4 run by themselves, and all four blocks cover only part of their rule.
- **11 load in every session, and none is seen only by opening its page.** Eleven were until 2026-12-30, when each got a line in the kernel, a `CLAUDE.md` or a skill. That makes them visible, not enforced.
- **The other 34 arrive with their folder or skill** (12 vault, 18 projects, 4 skill), or when a session follows the kernel's instruction to read the folder's rules.
- **Control is the weakest job.** One of its rules is enforced automatically: after two background runs with no new direction, a third is stopped until there is a [fresh read](./agent-run-control.md#worked-example-catching-a-wrong-approach) or the agent marks it short. The check on phase order exists only for the RE projects and has to be run.
- **The commit check does all the automatic checking seen working here**, and it only looks at links, the index, captures (git-ignored ones too) and whether a new page has a fresh-reader note. It skips merges, and passes with a warning if Python is missing.
- **The vault's own hooks don't work in sessions started from the home folder, and all 40 sessions on record here started there.** Two failures were seen:
  - *Not run at all.* On 2026-12-29, two edits to a throwaway file under `raw/` both went through. The likely cause is that such a session doesn't use the vault's settings.
  - *Run, but not found.* On 2026-10-20, one session did call two of them, and all 22 calls failed because their path resolved to the home folder. Those errors don't stop an edit.
- **Three hooks are now installed at user level on this machine** ([setup](../notes/memory-bootstrap.md#1b-user-level-hooks-and-the-kernel-pointer-added-2026-12-29)). Tested live the same day, the `raw/` guard refused an edit to an existing file and allowed a new capture. In a new session started from the home folder, the reminder about unindexed pages appeared when a turn ended with one. It doesn't look at `method/`; the commit check does. The fresh-read hook stopped a third background run in the session that installed it, and let it through once it was marked short. Other machines need the same setup, which is now one command.
- **The same thing may decide which rules load.** The vault and projects rules may not arrive in a session started elsewhere. The kernel now tells a session to read them itself. Tested once, on 2026-12-29: a new session given an ordinary project task, with no hint about the rules, opened the project rules first and named the kernel as the reason. It is still only a written instruction. After a kernel edit, test in a new session, because one already running, and any helper it starts, keeps the old text.

## Plan: what should happen next?
| Rule | Strength | Home | Loads |
|---|---|---|---|
| Reuse or convert what exists before building new | Show | kernel; [vault manual](../CLAUDE.md#grounding-discipline--read-first-non-negotiable) | always |
| Classify the problem before choosing the method | Show (RE only) | kernel; [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project) | always |
| Fix the foundation; don't special-case a demo | Tell | kernel | always |
| Name the blocker before building an expensive tool | Tell | [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project) | projects |
| Start a project with a goal, the strongest check available and a tool registry | Show | `new-project` skill; [Anchor Method](./anchor-method.md#the-kickoff-checklist-what-a-new-project-installs-on-day-one) | skill |
| Use a helper when a question needs more than about five files | Tell | [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project) | projects |

## Execute: how do we do it safely?
| Rule | Strength | Home | Loads |
|---|---|---|---|
| Never change or delete a capture in `raw/` | Block for the edit tools, where the user-level hook is installed; the commit check covers other changes, using local fingerprints for files git ignores | [vault manual](../CLAUDE.md#raw-ingestion-workflow) | vault |
| Keep employer material out of the public repo | Block (only `raw/work/`) | [vault manual](../CLAUDE.md#-the-vault-repo-is-public--raw-is-not-exempt) | vault |
| One writer; the coordinator holds context and checks last | Show | [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project) | projects |
| Scripts do mechanical work; agents do only the unknown part | Show | [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project) | projects |
| Give helpers small tasks; pass results, not transcripts | Tell | [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project); [Building Swarms](./swarm-construction-rules.md#the-rules-translated) | projects |
| Run independent reads in parallel, or one after another when the usage limit is the bottleneck | Tell | [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project) | projects |
| Use logical repo names, never absolute paths | Check, by hand (project pages only) | kernel; [vault manual](../CLAUDE.md#grounding-discipline--read-first-non-negotiable) | always |
| Derive a file's location; don't hardcode it | Tell | [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project) | projects |
| Commit to master, and push before stopping | Tell | [vault manual](../CLAUDE.md#git--commit-straight-to-master-and-push-before-you-stop) | vault |
| Resolve merge conflicts by class; regenerate derived files | Show | [Multi-Machine Sync](../notes/vault-multi-machine-sync.md#conflict-taxonomy--resolve-by-class-not-file-by-file) | vault |
| Register each project fully, with a remote from the start | Check, by hand | `new-project` skill | skill |
| Build small reusable skills; save repeated logic as scripts | Show | [vault manual](../CLAUDE.md#how-claude-should-work-with-this-vault); [Skill Engineering](../notes/claude-code-skill-engineering.md) | vault |

## Reflect: was it right?
| Rule | Strength | Home | Loads |
|---|---|---|---|
| An empty or failed result is not evidence | Tell | kernel | always |
| Check against a different, lower source, not a second opinion | Block, in part (a naming walk won't start without a lower layer; one mode skips the separate checker) | kernel; [lesson 2](./lessons-across-projects.md#2-check-against-something-with-a-different-origin) | always |
| Trust no check until a planted fault makes it fail | Show | kernel; [lesson 1](./lessons-across-projects.md#1-a-passing-check-means-little-until-you-have-seen-it-fail) | always |
| Before publishing a finding, have a fresh agent try to break it | Check, auto (only that a new `method/` or `research/` page has a note, not that the check was done well) | [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project) | projects |
| Search as hard for the case against as for the case for | Tell | kernel | always |
| Doubt a welcome number; confirm it on cases not used for tuning | Tell | [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project); [the four rules](./lest-testing-vs-re-rules.md#the-four-rules) | projects |
| A reference grades finished work and never feeds it | Tell | [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project); [RE Build Tool](./re-controller.md#decisions-chris-2026-10-26) | projects |
| Apply new names only if regeneration shows pure renames | Check, by hand | [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project); emu-harness `PHASES.md` | projects |
| Trust what a tool does, not what its documentation says | Tell | [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project) | projects |

## Remember: what do we keep, and can we find it?
| Rule | Strength | Home | Loads |
|---|---|---|---|
| Index every new page | Check, auto | [vault manual](../CLAUDE.md#how-claude-should-work-with-this-vault) | vault |
| Keep index entries short; detail goes in the page | Check, auto | [vault manual](../CLAUDE.md#how-claude-should-work-with-this-vault) | vault |
| Keep pages lean: point, don't dump | Show | kernel; [vault manual](../CLAUDE.md#how-claude-should-work-with-this-vault) | always |
| Links and section links must resolve | Check, auto | [vault manual](../CLAUDE.md#how-claude-should-work-with-this-vault); [commit check](../tools/README.md#commit-checkpy--the-commit-check-keep-new-debt-out) | vault |
| Link both ways; tie a general idea to its evidence | Check, by hand (ledgers only) | [Specimen & Thesis](./specimen-and-thesis.md) | vault |
| Derive tag indexes with the tools | Check, by hand | [vault manual](../CLAUDE.md#how-claude-should-work-with-this-vault); [tools README](../tools/README.md#vault-tagindexpy--regenerate-the-tag-reverse-indexes-the-derive-indexes-half) | vault |
| Search the open questions before filing something as new | Show | [vault manual](../CLAUDE.md#grounding-discipline--read-first-non-negotiable) | vault |
| Record a fact's cause, or don't record it | Tell | [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project) | projects |
| Bring project findings back to the vault | Tell | [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project) | projects |
| Memory indexes hold pointers; promote, then evict | Show | [vault manual](../CLAUDE.md#memory-subsystem--how-to-derive--maintain-it-the-os-scheduler) | vault |
| Treat old notes as claims; keep the correction beside the claim | Tell | kernel; [lessons 7 and 8](./lessons-across-projects.md#can-you-trust-the-record) | always |
| A page built from a capture names its `raw/` path | Show | `vault-ingest` skill | skill |

## Control: continue, retry, ask, stop or hand off?
| Rule | Strength | Home | Loads |
|---|---|---|---|
| When unsure, ask or state the gap | Tell | kernel | always |
| When stuck or finding nothing, stop and question the premise | Tell | [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project); [signs of spinning](./anchor-method.md#the-director-owns-recalibration--the-convergence-gate-the-method-was-missing) | projects |
| Before another long run with no new direction, have a fresh agent read the record | Block, in part (only background runs, where the user-level hook is installed; it takes the agent's word on what is short and that Chris saw the answer) | [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project) | projects |
| One task per session; write a next-session entry and start fresh | Show | [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project) | projects |
| Do phases in order; rerun a gate when its tools change | Check, by hand (RE projects only) | [SDK](../projects/CLAUDE.md#the-sdk--rules-for-running-a-project); [RE Build Tool](./re-controller.md#half-2--the-phase-plan) | projects |
| Get Chris's go-ahead before bulk pages, outside actions or unattended edits | Show | the skills that do them | skill |

## Where a page claims more than the code does
Found by the inventory and confirmed in the files. All were corrected on 2026-12-29.

- **The vault manual** said a hook blocks edits under `raw/`. It now says where the hook runs, and that shell commands get past it.
- **The vault manual and the SDK** pointed to a table of canary tokens in the kernel, meant to show which layers loaded. The kernel here has none, so the lines now apply only where it exists.
- **The SDK** cites two memory notes that don't exist on this machine. It now says a note may be missing and the rule stands without it.
- **`new-project`** said a settings rule makes Claude ask before `gh repo create`. It now says not to count on one, and to ask Chris in chat.
- **The heartbeat's check script and the skills that named another machine's folder** now work from the vault's own location. The script failed here before and now runs from any folder.
- **The heartbeat's canary check** now reports "not set up" where the kernel has no table.
- **`vault-sync`** had tag back-links added by hand. It now uses the tool that derives them.

Four of the original six depend on the user-level Claude folder or a path, neither of which syncs between machines, and their text was written after this machine's kernel was rebuilt in July. So the likely cause is two live machines with different setups, not leftovers from the move. That is an inference.

## Rules that pull against each other
None known. Two were settled on 2026-12-29:
- **Fan-out:** the SDK said to send out agents in waves, while practice since [October](./re-controller.md#decisions-chris-2026-10-26) was one after another. Both hold. Chris: parallel made sense because the ROM work was highly parallel, but it hit the subscription's hourly token limit quickly, so "the general rule is fine, but other limitations changed the circumstances." The SDK now gives the rule and that reason. Its "one helper at a time" is only about isolating work.
- **Memory-only rules:** three rules existed only in memory notes on one machine. They are now in the SDK.

## Limits
One agent made the inventory, and the hooks, settings, walk code and claims above were checked by hand. **Fresh-reader check, 2026-12-29:** a second agent tried to break the page before it was published and raised twelve points, all accepted and corrected, two of them judgment calls. Labels on the eleven rows that were *opened* until 2026-12-30 are the least checked. A borderline case went to the weaker label. Career material was not read.

## Tags
[methodology](../tags/methodology.md) · [workflow](../tags/workflow.md) · [agents](../tags/agents.md) · [ai](../tags/ai.md)
