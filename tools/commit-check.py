#!/usr/bin/env python3
"""
commit-check.py — keep new debt out of the vault, one commit at a time.

Compares the vault before and after a commit and reports only what the commit makes WORSE.
Anything already wrong stays wrong quietly: old pages are never this commit's problem.

  links    a relative link that has no target in the repo (also: deleting or moving a page
           that others link to). Files kept offline by .gitignore are fine, except career/.
  index    a new page with no entry in INDEX.md (or an entry removed while the page stays).
  length   an INDEX.md entry over LIMIT characters of visible text that is new or got longer.

Run:  py -3 tools/commit-check.py                 staged changes (what the pre-commit hook does)
      py -3 tools/commit-check.py <before> <after>  any two commits
Exit: 0 = nothing worse; 1 = problems, listed with the fix.
"""
import importlib.util
import posixpath
import re
import subprocess
import sys
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
LIMIT = 300
PAGE_DIRS = ("research", "projects", "notes", "method")

# Same idea of "which files count" as the full audit, so the two can't disagree.
_spec = importlib.util.spec_from_file_location("vault_graph", Path(__file__).with_name("vault-graph.py"))
vg = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vg)

# Like vault-graph's LINK, but a target may contain (balanced) parentheses, as raw/ filenames do.
LINK = re.compile(r"\]\(((?:[^()\n]|\([^()\n]*\))+)\)")
CODE = re.compile(r"^(```|~~~).*?^\1|`[^`\n]+`", re.MULTILINE | re.DOTALL)
SCHEME = re.compile(r"^[a-z][a-z0-9+.-]*:|^[/<]", re.IGNORECASE)
ENTRY = re.compile(r"^\s*[-*] .*?\[[^\]]*\]\(([^)]+)\)")


def git(*args, data=None):
    r = subprocess.run(["git", *args], cwd=VAULT, input=data, capture_output=True)
    if r.returncode and args[0] != "check-ignore":
        sys.exit(f"commit-check: git {args[0]} failed: {r.stderr.decode('utf-8', 'replace')}")
    return r.stdout


def judged(path):
    parts = path.split("/")
    return (path.endswith(".md") and not vg.EXCLUDE & set(parts)
            and parts[-1] not in vg.EXCLUDE_FILES and not parts[-1].startswith("_"))


class Snapshot:
    """The vault as of one git tree: which files exist, and the text of the pages we judge."""

    def __init__(self, rev):
        self.files, blobs = set(), {}
        for row in git("ls-tree", "-r", "-z", rev).decode("utf-8").split("\0"):
            if row:
                meta, path = row.split("\t", 1)
                self.files.add(path)
                if judged(path):
                    blobs[path] = meta.split()[2]
        self.dirs = {"."}
        for f in self.files:
            while (f := posixpath.dirname(f)) and f not in self.dirs:
                self.dirs.add(f)
        out = git("cat-file", "--batch", data="\n".join(blobs.values()).encode() + b"\n")
        self.text, at = {}, 0
        for path in blobs:
            head_end = out.index(b"\n", at)
            size = int(out[at:head_end].split()[2])
            self.text[path] = out[head_end + 1: head_end + 1 + size].decode("utf-8", "replace")
            at = head_end + 2 + size

    def target(self, src, link):
        """Repo path a link points at, or None if it isn't a relative link."""
        link = re.sub(r"\s+[\"'].*$", "", link.strip())
        if SCHEME.match(link) or not (t := vg.clean_target(link)):
            return None
        t = posixpath.normpath(posixpath.join(posixpath.dirname(src), t))
        return None if t.startswith("..") else t

    def broken(self):
        for src, text in self.text.items():
            for link in LINK.findall(CODE.sub("", text)):
                t = self.target(src, link)
                if t and t not in self.files and t not in self.dirs:
                    yield src, link, t

    def index_links(self):
        found = {self.target("INDEX.md", x) for x in LINK.findall(self.text.get("INDEX.md", ""))}
        return found | {f"{t}/README.md" for t in found if t}

    def unindexed(self):
        listed = self.index_links()
        return {p for p in self.text if p.split("/")[0] in PAGE_DIRS and p not in listed}

    def entries(self):
        """INDEX.md entries: target -> length of the text a reader sees (URLs don't count)."""
        out = {}
        for line in self.text.get("INDEX.md", "").splitlines():
            if m := ENTRY.match(line):
                seen = LINK.sub("]", line).strip()
                t = self.target("INDEX.md", m.group(1)) or m.group(1)
                out[t] = max(out.get(t, 0), len(seen))
        return out


def offline(paths):
    """Of these missing targets, those that exist here and are deliberately gitignored (transcripts,
    local-paths.md). Not career/: that is a private repo and the vault never links into it."""
    here = [p for p in paths if not p.startswith("career/") and (VAULT / p).exists()]
    if not here:
        return set()
    return set(git("check-ignore", "-z", "--stdin", data="\0".join(here).encode()).decode("utf-8").split("\0"))


def check(before, after):
    old, new = Snapshot(before), Snapshot(after)
    moved = {}  # new path -> old path, so a rename isn't mistaken for a new page
    row = git("diff-tree", "-r", "-M", "--diff-filter=R", "--name-status", "-z", before, after).decode("utf-8").split("\0")
    for i in range(0, len(row) - 2, 3):
        moved[row[i + 2]] = row[i + 1]
    was = lambda p: moved.get(p, p)
    problems = []

    known = {(src, link) for src, link, _ in old.broken()}
    fresh = {(src, link, t) for src, link, t in new.broken() if (was(src), link) not in known}
    skip = offline({t for _, _, t in fresh})
    for src, link, t in sorted(fresh):
        if t not in skip:
            why = "exists here but isn't in git" if (VAULT / t).exists() else "no such file"
            problems.append(f"link    {src} -> {link}  ({why})")

    already = old.unindexed()
    for p in sorted(new.unindexed()):
        if was(p) not in already:
            problems.append(f"index   {p} has no entry in INDEX.md")

    lengths = old.entries()
    for t, n in sorted(new.entries().items()):
        if n > LIMIT and n > lengths.get(was(t), 0):
            problems.append(f"length  INDEX.md entry for {t} is {n} characters (limit {LIMIT})")
    return problems


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) == 3:
        before, after = sys.argv[1:]
    elif len(sys.argv) == 1:
        before, after = "HEAD", git("write-tree").decode().strip()  # the staged version, not the working copy
    else:
        sys.exit(__doc__)
    problems = check(before, after)
    if not problems:
        return 0
    print(f"commit-check: this commit adds {len(problems)} problem(s). Older ones are not listed.\n")
    print("\n".join(f"  {p}" for p in problems))
    print("\nFix: correct the link or `git add` its target; add a one-line INDEX.md entry;"
          "\nmove an entry's detail into the page it points to. Then stage the fix and commit again.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
