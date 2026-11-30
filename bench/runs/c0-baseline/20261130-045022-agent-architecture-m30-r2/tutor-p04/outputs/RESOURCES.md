# Agent architecture Resources

## Knowledge

- [Article: "How we built our multi-agent research system" (Anthropic Engineering)](https://www.anthropic.com/engineering/built-multi-agent-research-system)
  First-party account of a production multi-agent system: where it beat a single agent (breadth-first research, 90.2% on their internal eval), what it cost (~15x the tokens of a chat; a single agent ~4x), and its coordination failure modes (spawning too many subagents, duplicate work, blocked orchestrator). Use for: when splitting across agents pays off, cost per request, orchestrator/subagent design.
- [Article: "Don't Build Multi-Agents" (Cognition)](https://cognition.com/blog/dont-build-multi-agents)
  Practitioner case against splitting decision-making across agents: share full context and traces, not summaries; "actions carry implicit decisions, and conflicting decisions carry bad results"; separate agents fragment badly on write-heavy tasks. Use for: when not to split, and the context-sharing principle.

## Wisdom (Communities)

- None curated yet. Add one when a lesson or design-review prep can use it.
