#!/usr/bin/env node
// PreToolUse guard on background runs: catch work that may be going in circles.
//
// Two background runs, long or short, have started since the last reset, and here comes another. A long one
// waits until a fresh agent has read the record and said what it would do. In a paper trial on six past NA1
// runs (2026-12-29), fresh agents declined both bad races and went ahead with four good ones. Evidence and
// limits: method/agent-run-control.md.
//
// What resets the count:
//   - a git commit that succeeded
//   - a message Chris typed, 25+ words (button presses are shorter), including one typed mid-turn
//   - a finished Agent call whose description starts with "fresh read"
// What passes without a reset:
//   - a run marked  "# short: <minutes, or why it isn't a test run>"   (under 30 minutes, a server, a wait)
//   - a run marked  "# no fresh read: <reason>"                        (Chris said to go ahead anyway)
//
// What it can't see: how long a run takes ("short" is the agent's word), whether Chris was shown the answer,
// runs started inside a helper, or anything from an earlier session. Every stop and marker is logged to
// logs/fresh-read.log so the rate can be reviewed. Stateless: read from the session's own transcript.
// Exits 0 on any error.

const fs = require('fs');
const path = require('path');

const MARK = '[fresh-read]';
const PRIOR_RUNS = 2;
const REAL_MESSAGE_WORDS = 25;
const NOT_CHRIS = ['<', 'This session is being continued', '[SYSTEM', 'Another Claude session'];

const textOf = (c) =>
  typeof c === 'string'
    ? c
    : (Array.isArray(c) ? c : []).filter((x) => x.type === 'text').map((x) => x.text || '').join('\n');

const isShell = (name) => name === 'Bash' || name === 'PowerShell';

// `git commit` run as a command: not `git log --grep commit`, a dry run, or text being written to a file.
const COMMIT = /(?:^|[\n;&|(]|\bthen\b|\bdo\b)\s*git(?:\.exe)?(?:\s+(?:-[cC]\s+(?:"[^"]*"|'[^']*'|\S+)|--?[\w-]+(?:=\S+)?))*\s+commit(?![\w./-])(?![^\n;&|]*--dry-run)/;

const HEREDOC = /<<-?\s*(['"]?)(\w+)\1([^\n]*)\n[\s\S]*?\n\s*\2(?=\s|$)/g; // bash
const HERESTRING = /@(['"])\r?\n[\s\S]*?\n\1@/g; // PowerShell
const isCommit = (cmd) => COMMIT.test(cmd.replace(HEREDOC, '$3').replace(HERESTRING, "''"));

const isDirection = (s) =>
  !NOT_CHRIS.some((p) => s.startsWith(p)) && s.split(/\s+/).length >= REAL_MESSAGE_WORDS;

// Background runs started since the last reset, not counting `selfId` or runs this hook stopped.
function runsSinceReset(lines, selfId) {
  let runs = [];
  const commits = new Set(); // calls waiting for their result
  const reads = new Set();
  for (const line of lines) {
    // A background Agent reports back in a notification that names the call.
    if (reads.size && line.includes('<status>completed</status>')) {
      for (const id of reads) {
        if (line.includes(`<tool-use-id>${id}</tool-use-id>`)) {
          reads.delete(id);
          runs = [];
        }
      }
    }
    if (!/run_in_background|commit|fresh read|queued_command|"type": ?"user"/i.test(line)) continue;
    let r;
    try {
      r = JSON.parse(line);
    } catch {
      continue;
    }
    if (r.isSidechain || r.isMeta) continue;
    const c = r.message && r.message.content;
    if (r.type === 'assistant') {
      for (const x of Array.isArray(c) ? c : []) {
        if (x.type !== 'tool_use') continue;
        const i = x.input || {};
        if (isShell(x.name) && i.run_in_background) {
          if (x.id !== selfId) runs.push(x.id);
        } else if (isShell(x.name) && isCommit(i.command || '')) {
          commits.add(x.id);
        } else if (x.name === 'Agent' && /^\s*fresh read/i.test(i.description || '')) {
          reads.add(x.id);
        }
      }
    } else if (r.type === 'user') {
      for (const x of Array.isArray(c) ? c : []) {
        if (x.type !== 'tool_result') continue;
        const out = JSON.stringify(x.content || '');
        if (commits.delete(x.tool_use_id) && !x.is_error) runs = [];
        if (reads.has(x.tool_use_id) && (x.is_error || !/async agent launched/i.test(out))) {
          reads.delete(x.tool_use_id);
          if (!x.is_error) runs = [];
        }
        if (x.is_error && out.includes(MARK)) runs = runs.filter((id) => id !== x.tool_use_id);
      }
      if (isDirection(textOf(c).trim())) runs = [];
    } else if (r.attachment && r.attachment.type === 'queued_command') {
      // Typed by Chris while the agent was working.
      const o = r.attachment.origin;
      if ((!o || o.kind === 'human') && isDirection(textOf(r.attachment.prompt).trim())) runs = [];
    }
  }
  return runs.length;
}

const MESSAGE =
  `${MARK} Paused: at least ${PRIOR_RUNS} background runs have started since the last commit, fresh read or real ` +
  'direction from Chris.\n' +
  '- If this run takes under 30 minutes, or is a server or a wait, run it again with a comment line saying so: ' +
  '# short: <minutes or what it is>\n' +
  '- Otherwise get a fresh read first. Write the record since the current question began to a file, with Chris\'s ' +
  'earlier direction on it and the planned run. Start one Agent whose description starts with "Fresh read", and wait for its answer. Ask it to read ' +
  'that file only and say what it would do next: it may start the planned run, change it, or do something else. ' +
  'Don\'t share your doubts or ask if you are stuck. Show Chris its answer before starting. If it would hold the ' +
  'run, Chris decides. If it would go ahead, that is not proof the run is right.\n' +
  '- If Chris has said to skip the read: # no fresh read: <reason>';

function log(what, data, detail) {
  try {
    const dir = path.resolve(__dirname, '..', '..', 'logs');
    const session = String(data.session_id || '').slice(0, 8);
    fs.appendFileSync(path.join(dir, 'fresh-read.log'),
      [new Date().toISOString(), session, what, detail.replace(/\s+/g, ' ').slice(0, 120)].join('\t') + '\n');
  } catch {
    /* best-effort */
  }
}

function main(input) {
  const data = JSON.parse(input);
  const i = data.tool_input || {};
  if (!isShell(data.tool_name) || !i.run_in_background || data.agent_id) return;
  const lines = fs.readFileSync(data.transcript_path, 'utf8').split('\n');
  if (runsSinceReset(lines, data.tool_use_id) < PRIOR_RUNS) return;
  const marker = /^[ \t]*#[ \t]*(short|no fresh read):[ \t]*(\S.*)$/im.exec(i.command || '');
  if (marker) {
    log(marker[1].toLowerCase(), data, marker[2]);
    return;
  }
  log('stopped', data, i.description || '');
  process.stdout.write(JSON.stringify({
    hookSpecificOutput: { hookEventName: 'PreToolUse', permissionDecision: 'deny', permissionDecisionReason: MESSAGE },
  }));
}

if (require.main === module) {
  let input = '';
  process.stdin.on('data', (d) => (input += d));
  process.stdin.on('end', () => {
    try {
      main(input);
    } catch {
      /* never break a session */
    }
    process.exit(0);
  });
} else {
  module.exports = { runsSinceReset, PRIOR_RUNS };
}
