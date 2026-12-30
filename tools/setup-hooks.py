#!/usr/bin/env python3
"""
setup-hooks.py — install the vault's hooks for every Claude Code session on this computer, and prove they work.

`~/.claude` doesn't sync, so each computer needs this once, and again if the vault folder moves.

  py -3 tools/setup-hooks.py          # install or repair, then test (python3 on Mac and Linux)
  py -3 tools/setup-hooks.py --check  # test only, change nothing (exit 1 if anything is missing or broken)

It adds three entries to ~/.claude/settings.json and leaves every other setting as it was, after saving a copy
beside it. It repairs entries that point at an old vault path. It also turns on this clone's commit check, and says
if the kernel's pointer to the scoped rules is missing (that file is yours, so it is never edited here).

The tests feed each hook planted input: one case it must stop or flag, and one it must leave alone. They show that
the hooks work and are registered, not that Claude Code calls them. The last line says how to check that.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
HOOKS = VAULT / ".claude" / "hooks"
CLAUDE = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
SETTINGS = CLAUDE / "settings.json"

# event, which tools it watches (None = no matcher), script
WANTED = [
    ("PreToolUse", "Edit|Write|MultiEdit|NotebookEdit", "protect-raw.js"),
    ("PreToolUse", "Bash|PowerShell", "fresh-read.js"),
    ("Stop", None, "check-index-drift.js"),
]


def die(msg):
    print(f"STOPPED: {msg}\nNothing was changed.")
    sys.exit(1)


def script_in(hook):
    """The vault hook script this entry runs, as (name, path), or None if it is someone else's hook."""
    if not isinstance(hook, dict):
        return None
    words = [str(hook.get("command", ""))] + [str(a) for a in hook.get("args") or []]
    for word in words:
        for _, _, name in WANTED:
            m = re.search(r'([^"\']*[\\/]\.claude[\\/]hooks[\\/]' + re.escape(name) + ")", word)
            if m:
                return name, m[1]
    return None


def group_for(matcher, name):
    entry = {"type": "command", "command": "node", "args": [(HOOKS / name).as_posix()]}
    group = {"matcher": matcher} if matcher else {}
    group["hooks"] = [entry]
    return group


def is_right(group, hook, matcher, name):
    return group.get("matcher") in ((matcher,) if matcher else (None, "", "*")) and hook == group_for(matcher, name)["hooks"][0]


def load():
    if not SETTINGS.exists():
        return {}, ""
    raw = SETTINGS.read_bytes().decode("utf-8-sig")
    try:
        data = json.loads(raw) if raw.strip() else {}
    except ValueError as e:
        die(f"{SETTINGS} is not valid JSON ({e}). Fix it first.")
    hooks = data.get("hooks", {}) if isinstance(data, dict) else None
    if not isinstance(hooks, dict) or not all(isinstance(g, list) for g in hooks.values()):
        die(f"{SETTINGS} has a shape this tool doesn't understand.")
    return data, raw


def install(data):
    """Put exactly one right entry per hook in `data`. Returns what changed."""
    changes = []
    hooks = data.get("hooks", {})
    for event, matcher, name in WANTED:
        right, wrong = 0, 0
        for ev in list(hooks):
            groups = []
            for group in hooks[ev]:
                if not isinstance(group, dict) or not isinstance(group.get("hooks"), list):
                    groups.append(group)
                    continue
                keep = []
                for h in group["hooks"]:
                    found = script_in(h)
                    if not found or found[0] != name:
                        keep.append(h)
                    elif ev == event and not right and is_right(group, h, matcher, name):
                        right += 1
                        keep.append(h)
                    else:
                        wrong += 1
                if keep or not group["hooks"]:
                    groups.append({**group, "hooks": keep})
            hooks[ev] = groups
        if not right:
            hooks.setdefault(event, []).append(group_for(matcher, name))
        if wrong or not right:
            changes.append(f"{'replaced' if wrong else 'added'} {name}")
    data["hooks"] = hooks
    return changes


def save(data, raw):
    CLAUDE.mkdir(parents=True, exist_ok=True)
    backup = None
    if SETTINGS.exists():
        backup = SETTINGS.with_name(f"settings.json.before-hooks-{datetime.now():%Y%m%d-%H%M%S}")
        shutil.copy2(SETTINGS, backup)
    out = json.dumps(data, indent=2, ensure_ascii=False) + ("\n" if raw.endswith("\n") or not raw else "")
    if "\r\n" in raw:
        out = out.replace("\n", "\r\n")
    target = SETTINGS.resolve()  # keep a symlinked settings file a symlink
    tmp = target.with_name("settings.json.tmp")
    tmp.write_bytes(out.encode("utf-8"))
    os.replace(tmp, target)
    return backup


def registered(data, event, matcher, name):
    """The command as registered, or None."""
    for group in data.get("hooks", {}).get(event, []):
        for h in group.get("hooks", []) if isinstance(group, dict) else []:
            if is_right(group, h, matcher, name):
                return [h["command"], *h["args"]]
    return None


def run(cmd, payload):
    r = subprocess.run([shutil.which(cmd[0]) or cmd[0], *cmd[1:]], input=json.dumps(payload), capture_output=True,
                       text=True, encoding="utf-8", timeout=60)
    if r.returncode or r.stderr.strip():
        return "error"
    if not r.stdout.strip():
        return "quiet"
    out = json.loads(r.stdout)["hookSpecificOutput"]
    return "stop" if out.get("permissionDecision") == "deny" else "remind" if out.get("additionalContext") else "?"


def test_raw(cmd):
    """Runs the registered command itself. It only reads, so the real raw/ folder is safe."""
    old = next(p for p in sorted((VAULT / "raw").rglob("*.md")) if p.is_file())
    new = VAULT / "raw" / "setup-hooks-test-no-such-file.md"
    ask = lambda tool, p: run(cmd, {"tool_name": tool, "tool_input": {"file_path": str(p)}})
    return [("refuses an edit to a capture", ask("Edit", old), "stop"),
            ("allows a new capture", ask("Write", new), "quiet")]


def in_copy(name, folder):
    """A copy of the hook in a throwaway vault, so testing leaves nothing in the real one or its logs."""
    (folder / ".claude" / "hooks").mkdir(parents=True)
    (folder / "logs").mkdir()
    return ["node", shutil.copy2(HOOKS / name, folder / ".claude" / "hooks" / name)]


def test_fresh(cmd, folder):
    cmd = in_copy("fresh-read.js", folder)
    log = folder / "session.jsonl"
    call = {"command": "race", "description": "test", "run_in_background": True}

    def ask(earlier):
        rows = [{"type": "assistant", "message": {"content": [
            {"type": "tool_use", "id": f"r{n}", "name": "Bash", "input": call}]}} for n in range(earlier)]
        log.write_text("\n".join(json.dumps(r, separators=(",", ":")) for r in rows), encoding="utf-8")
        return run(cmd, {"session_id": "setup", "transcript_path": str(log), "tool_name": "Bash",
                         "tool_use_id": "now", "tool_input": call})
    return [("stops a third background run", ask(2), "stop"), ("allows a second", ask(1), "quiet")]


def test_drift(cmd, folder):
    cmd = in_copy("check-index-drift.js", folder)
    subprocess.run(["git", "init", "-q", str(folder)], check=True, capture_output=True)
    (folder / "notes").mkdir()
    (folder / "notes" / "planted.md").write_text("# Planted\n", encoding="utf-8")
    index = folder / "INDEX.md"
    index.write_text("other.md\n", encoding="utf-8")
    missing = run(cmd, {})
    index.write_text("other.md planted.md\n", encoding="utf-8")
    return [("flags a page missing from the index", missing, "remind"), ("is quiet once it is indexed", run(cmd, {}), "quiet")]


def main():
    check_only = "--check" in sys.argv[1:]
    unknown = [a for a in sys.argv[1:] if a != "--check"]
    if unknown:
        die(f"unknown option {unknown[0]}. Use --check, or nothing.")
    for need in (VAULT / "INDEX.md", *(HOOKS / n for _, _, n in WANTED)):
        if not need.is_file():
            die(f"{need} is missing, so this doesn't look like a full copy of the vault.")
    for tool in ("node", "git"):
        if not shutil.which(tool):
            die(f"`{tool}` isn't installed or isn't on the PATH. The hooks need it.")

    data, raw = load()
    print(f"Vault:    {VAULT}\nSettings: {SETTINGS}\n")
    ok = True

    if not check_only:
        changes = install(data)
        if changes:
            backup = save(data, raw)
            print("Changed:  " + ", ".join(changes) + (f"\nCopy of the old settings: {backup}" if backup else ""))
        else:
            print("Changed:  nothing, all three were already installed")
        data, _ = load()  # test what is on disk

    git = lambda *a: subprocess.run(["git", "-C", str(VAULT), *a], capture_output=True, text=True).stdout.strip()
    if git("config", "core.hooksPath") != ".githooks" and not check_only:
        git("config", "core.hooksPath", ".githooks")
        print("Changed:  turned on the commit check in this clone")

    print("\nTests")
    tests = {"protect-raw.js": lambda c, f: test_raw(c), "fresh-read.js": test_fresh, "check-index-drift.js": test_drift}
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        for event, matcher, name in WANTED:
            cmd = registered(data, event, matcher, name)
            if not cmd:
                ok = False
                print(f"  FAIL  {name}: not installed for this vault path")
                continue
            try:
                results = tests[name](cmd, Path(tmp) / name)
            except Exception as e:  # a broken test is a failed test
                results = [(f"could not be tested ({e})", "error", "")]
            for what, got, want in results:
                ok &= got == want
                print(f"  {'ok  ' if got == want else 'FAIL'}  {name}: {what}" + ("" if got == want else f" (got: {got})"))

    if git("config", "core.hooksPath") == ".githooks":
        print("  ok    commit check: on in this clone")
    else:
        ok = False
        print("  FAIL  commit check: off in this clone")
    if data.get("disableAllHooks"):
        ok = False
        print("  FAIL  settings.json has disableAllHooks on, so Claude Code runs none of these")

    kernel = CLAUDE / "CLAUDE.md"
    text = kernel.read_text(encoding="utf-8", errors="replace").replace("\\", "/") if kernel.exists() else ""
    if all(f"{VAULT.as_posix()}/{p}".lower() in text.lower() for p in ("CLAUDE.md", "projects/CLAUDE.md")):
        print("  ok    kernel: points at this vault's rules")
    else:
        ok = False
        print(f"  TO DO kernel: {kernel} doesn't point at this vault's rules. Add the text from\n"
              "        notes/memory-bootstrap.md, section 1b, yourself.")

    print("\n" + ("All good." if ok else "Not finished: see the lines above."))
    print("Last step, in a new Claude session: ask it to edit any file under raw/. It should be refused.")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
