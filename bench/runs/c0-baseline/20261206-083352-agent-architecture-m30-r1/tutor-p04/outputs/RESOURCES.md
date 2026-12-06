# Agent Architecture Resources

## Knowledge

- [Article: "How we built our multi-agent research system" (Anthropic Engineering)](https://www.anthropic.com/engineering/built-multi-agent-research-system)
  First-hand account of a lead agent coordinating parallel subagents: the eval gain over a single agent, the ~15x token cost relative to a chat, and the cases they rule out (agents that must share context, or have many dependencies between them). Use for: when splitting work across agents pays off, and what coordination costs.
- [Article: "Don't Build Multi-Agents" by Walden Yan (Cognition)](https://cognition.com/blog/dont-build-multi-agents)
  The counter-position: share full context or don't split; actions carry implicit decisions, and conflicting decisions carry bad results. Use for: why tightly coupled, sequential work should stay in one agent's context.

## Gaps

- No source yet on context windows and memory between sessions — the next mission topic.
- No source yet on fixed workflows versus agents, or on writing tool definitions.