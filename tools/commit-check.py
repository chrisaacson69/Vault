#!/usr/bin/env python3
"""
commit-check.py — keep new debt out of the vault, one commit at a time.

Compares the vault before and after a commit and reports only what the commit makes WORSE.
Anything already wrong stays wrong quietly: old pages are never this commit's problem.

  links    a relative link that has no target in the repo (also: deleting or moving a page
           that others link to). Files kept offline by .gitignore are fine, except career/.
  section  a link to a `#section` its page doesn't have (also: renaming or removing a heading
           that others link to). Names follow GitHub's rule, as the site's do (site-links.js).
  index    a new page with no entry in INDEX.md (or an entry removed while the page stays).
  length   an INDEX.md entry over LIMIT characters of visible text that is new or got longer.
  raw      an existing capture under raw/ that was changed or deleted, by whatever tool. New captures,
           moves that keep the content, and captures taken out of git but kept here are fine. Not
           judged: raw/output/ (we generate it) and dotfiles. Gitignored transcripts are invisible here.
  reader   a new page in method/ or research/ (READMEs aside) that doesn't say whether a fresh reader tried
           to break it: a "Fresh-reader check" note with a date, or "not needed" and a reason (or the note
           removed later). It shows that the question was answered, not that the check was done well.

Run:  py -3 tools/commit-check.py                 staged changes (what the pre-commit hook does)
      py -3 tools/commit-check.py <before> <after>  any two commits
Exit: 0 = nothing worse; 1 = problems, listed with the fix.
"""
import difflib
import html
import importlib.util
import posixpath
import re
import subprocess
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

VAULT = Path(__file__).resolve().parent.parent
LIMIT = 300
PAGE_DIRS = ("research", "projects", "notes", "method")
READER_DIRS = ("research", "method")  # where findings are published
RAW_OPEN = "raw/output/"  # our own generated output, not a source

# Same idea of "which files count" as the full audit, so the two can't disagree.
_spec = importlib.util.spec_from_file_location("vault_graph", Path(__file__).with_name("vault-graph.py"))
vg = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vg)

# Like vault-graph's LINK, but a target may contain (balanced) parentheses, as raw/ filenames do.
LINK = re.compile(r"\]\(((?:[^()\n]|\([^()\n]*\))+)\)")
CODE = re.compile(r"^(```|~~~).*?^\1|`[^`\n]+`", re.MULTILINE | re.DOTALL)
SCHEME = re.compile(r"^[a-z][a-z0-9+.-]*:|^[/<]", re.IGNORECASE)
ENTRY = re.compile(r"^\s*[-*] .*?\[[^\]]*\]\(([^)]+)\)")

# "**Fresh-reader check, 2026-12-29:** ...", "**Fresh-reader check:** not needed, <reason>", or a section of
# that name whose first paragraph says the same.
READER = re.compile(r"^(?:#{2,6}[ \t]+|.*?\*\*)Fresh-reader check\b(.*(?:\n+(?!#).+)?)", re.IGNORECASE | re.MULTILINE)
READER_SAYS = re.compile(r"\b20\d\d-\d\d-\d\d\b|\bnot needed\b\W+\w+\W+\w+", re.IGNORECASE)

FRONT_MATTER = re.compile(r"\A\ufeff?---\n.*?\n---\n", re.DOTALL)
FENCE = re.compile(r"^[ >]*(```+|~~~+)")
HEADING = re.compile(r"^(?:[ ]*(?:>[ ]?|[-*+][ ]+|\d+[.)][ ]+))*[ ]*#{1,6}[ \t]+(.*?)(?:[ \t]+#+)?[ \t]*$")
UNDERLINE = re.compile(r"^ {0,3}(=+|-+)\s*$")
NOT_PARAGRAPH = re.compile(r"^\s*(?:$|[#>|<]|[-*+] |\d+[.)] )")
HTML_ID = re.compile(r"<[a-zA-Z][^>]*?\s(?:id|name)=[\"']([^\"']+)[\"']")


def slug(heading):
    """GitHub's name for a heading, from its markdown source."""
    code = []
    s = re.sub(r"(`+)(.+?)\1", lambda m: code.append(m[2].strip()) or f"\0{len(code) - 1}\0", heading)
    s = re.sub(r"!\[[^\]]*\]\((?:[^()]|\([^()]*\))*\)", "", s)
    s = re.sub(r"\[([^\]]*)\]\((?:[^()]|\([^()]*\))*\)", r"\1", s)
    s = html.unescape(re.sub(r"</?[a-zA-Z][^>]*>", "", s))
    s = re.sub(r"(?<!\w)(_+)(?=\S)(.+?)(?<=\S)\1(?!\w)", r"\2", s)  # _emphasis_, but not snake_case
    s = re.sub("\0(\\d+)\0", lambda m: code[int(m[1])], s)
    s = s.strip().lower()
    keep = lambda c: c in "- " or unicodedata.category(c)[0] in "LMN" or unicodedata.category(c) == "Pc"
    return "".join(c for c in s if keep(c)).replace(" ", "-")


def sections(text):
    """Every #section a page can be linked at: its headings, plus explicit HTML ids."""
    text = FRONT_MATTER.sub("", text.replace("\r\n", "\n"))
    names, fence, above = set(HTML_ID.findall(CODE.sub("", text))), None, ""
    for line in text.split("\n"):
        if m := FENCE.match(line):
            if fence is None:
                fence = m[1]
            elif m[1].startswith(fence):
                fence = None
            above = ""
            continue
        if fence:
            continue
        title = m[1] if (m := HEADING.match(line)) else (
            above if UNDERLINE.match(line) and not NOT_PARAGRAPH.match(above) else None)
        above = "" if title is not None else line
        if title is not None and (base := slug(title)):
            name, n = base, 0
            while name in names:
                n += 1
                name = f"{base}-{n}"
            names.add(name)
    return names


def git(*args, data=None):
    r = subprocess.run(["git", *args], cwd=VAULT, input=data, capture_output=True)
    if r.returncode and args[0] != "check-ignore":
        sys.exit(f"commit-check: git {args[0]} failed: {r.stderr.decode('utf-8', 'replace')}")
    return r.stdout


def judged(path):
    parts = path.split("/")
    return (path.endswith(".md") and not vg.EXCLUDE & set(parts)
            and parts[-1] not in vg.EXCLUDE_FILES and not parts[-1].startswith("_"))


def capture(path):
    return (path.startswith("raw/") and not path.startswith(RAW_OPEN)
            and not posixpath.basename(path).startswith("."))


class Snapshot:
    """The vault as of one git tree: which files exist, and the text of the pages we judge."""

    def __init__(self, rev):
        self.files, self._sections, blobs = set(), {}, {}
        self.captures = {}  # path -> blob id, so any change of content shows
        for row in git("ls-tree", "-r", "-z", rev).decode("utf-8").split("\0"):
            if row:
                meta, path = row.split("\t", 1)
                self.files.add(path)
                if capture(path):
                    self.captures[path] = meta.split()[2]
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

    def sections(self, page):
        if page not in self._sections:
            self._sections[page] = sections(self.text[page])
        return self._sections[page]

    def lost_sections(self):
        for src, text in self.text.items():
            for link in LINK.findall(CODE.sub("", text)):
                address, hash_, name = re.sub(r"\s+[\"'].*$", "", link.strip()).partition("#")
                if not name or SCHEME.match(address):
                    continue
                page = self.target(src, address) if address else src
                if page in self.dirs:
                    page = posixpath.normpath(f"{page}/README.md")
                if page in self.text and unquote(name) not in self.sections(page):
                    yield src, link, page, unquote(name)

    def index_links(self):
        found = {self.target("INDEX.md", x) for x in LINK.findall(self.text.get("INDEX.md", ""))}
        return found | {f"{t}/README.md" for t in found if t}

    def unindexed(self):
        listed = self.index_links()
        return {p for p in self.text if p.split("/")[0] in PAGE_DIRS and p not in listed}

    def unread(self):
        """Pages that could hold a finding and don't say whether a fresh reader checked them."""
        return {p for p, text in self.text.items()
                if p.split("/")[0] in READER_DIRS and posixpath.basename(p) != "README.md"
                and not any(READER_SAYS.search(m) for m in READER.findall(CODE.sub("", text.replace("\r\n", "\n"))))}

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

    known = {(src, link) for src, link, _, _ in old.lost_sections()}
    for src, link, page, name in sorted({x for x in new.lost_sections() if (was(x[0]), x[1]) not in known}):
        near = difflib.get_close_matches(name, new.sections(page), 1, 0.6)
        hint = f"did you mean #{near[0]}?" if near else f"no such section in {page}"
        problems.append(f"section {src} -> {link}  ({hint})")

    already = old.unindexed()
    for p in sorted(new.unindexed()):
        if was(p) not in already:
            problems.append(f"index   {p} has no entry in INDEX.md")

    already = old.unread()
    for p in sorted(new.unread()):
        if was(p) not in already:
            problems.append(f"reader  {p} doesn't say whether a fresh reader checked it")

    lengths = old.entries()
    for t, n in sorted(new.entries().items()):
        if n > LIMIT and n > lengths.get(was(t), 0):
            problems.append(f"length  INDEX.md entry for {t} is {n} characters (limit {LIMIT})")

    kept = set(new.captures.values())
    changed = {p for p, blob in old.captures.items() if new.captures.get(p) != blob}
    lost = {p for p in changed if p not in new.files and old.captures[p] not in kept}
    skip = offline(lost)
    for p in sorted(changed):
        if p in new.files:
            problems.append(f"raw     {p} was changed (captures are never edited)")
        elif p in lost - skip:
            problems.append(f"raw     {p} was deleted, or moved and edited")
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
    print("\nFix: correct the link or `git add` its target (if you renamed a heading, update the links to it);"
          "\nadd a one-line INDEX.md entry;"
          "\nmove an entry's detail into the page it points to;"
          "\nif the page states a finding, have one fresh agent try to break it, then add"
          "\n`**Fresh-reader check, <date>:** <result>`; if not, `**Fresh-reader check:** not needed, <reason>`;"
          "\nrestore a capture with `git restore --staged --worktree --source=HEAD -- <path>` and put the edit in the"
          "\npage made from it (only Chris decides to remove a capture: `git commit --no-verify`). Then stage the fix and commit again.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
