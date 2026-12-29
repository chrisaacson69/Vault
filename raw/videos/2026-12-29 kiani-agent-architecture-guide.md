---
source: https://www.youtube.com/watch?v=vTxnp2LThPs
author: Soheib Kiani
title: "How I Build AI Agents: A Complete Architecture Guide"
clipped: 2026-12-29
published: 2026-12-26
type: youtube
duration: "33:16"
---

Transcript (YouTube English captions, via yt-dlp) is in the gitignored sibling `2026-12-29 kiani-agent-architecture-guide.txt`,
with a time marker about every minute.

Ingested into [Running an Agent: Five Jobs and a Harness](../../method/agent-run-control.md).

## Chapters

- 0:00 The five jobs of every AI agent
- 1:02 The diagram: model, harness and five parts
- 2:25 Module 1: Planning, from a bad plan to a graph
- 5:08 ReAct, Tree of Thoughts and planning in two levels
- 6:58 Module 2: Execution, tool calls or code
- 9:10 Sandboxes, secrets and work that survives a crash
- 10:18 Module 3: Reflection, two papers that disagree
- 12:13 Testing the reviewer
- 12:59 Module 4: Memory inside a run and between runs
- 15:39 Where to store it, how to find it, when to read it
- 18:18 Module 5: Control loops, the state machine in code
- 20:11 Limits, progress and the "stuck" rule
- 22:09 The event log: resume, replay, one owner
- 23:59 Where safety lives
- 25:20 Agent design patterns, read by their weight
- 27:07 More agents, one writer, and A2A
- 28:19 Production: gateway, versions, evaluation, cost
- 31:02 The whole diagram, one job
- 32:41 The order to build it in

## Sources the video lists

- ReAct (2022): <https://arxiv.org/abs/2210.03629>
- LLMCompiler (2023): <https://arxiv.org/abs/2312.04511>
- ReWOO (2023): <https://arxiv.org/abs/2305.18323>
- Tree of Thoughts (2023): <https://arxiv.org/abs/2305.10601>
- CodeAct, Executable Code Actions (2024): <https://arxiv.org/abs/2402.01030>
- Large Language Models Cannot Self-Correct Reasoning Yet (2023): <https://arxiv.org/abs/2310.01798>
- Self-Refine (2023): <https://arxiv.org/abs/2303.17651>
- Reflexion (2023): <https://arxiv.org/abs/2303.11366>
- Lost in the Middle (2023): <https://arxiv.org/abs/2307.03172>
- MemGPT (2023): <https://arxiv.org/abs/2310.08560>
- Voyager (2023): <https://arxiv.org/abs/2305.16291>
- Generative Agents (2023): <https://arxiv.org/abs/2304.03442>
- Cognition, Multi-Agents: What's Actually Working (April 2026): <https://cognition.com/blog/multi-agents-working>
- Anthropic, Scaling Managed Agents (April 2026): <https://www.anthropic.com/engineering/managed-agents>
- A2A and MCP: <https://a2a-protocol.org/latest/topics/a2a-and-mcp/>
