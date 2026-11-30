# Agent architecture Resources

## Knowledge

- [Article: "How we built our multi-agent research system" (Anthropic Engineering)](https://www.anthropic.com/engineering/multi-agent-research-system)
  First-hand account of a production multi-agent system: where parallel agents beat one agent (broad, breadth-first research tasks, 90.2% better in their eval), what they cost (agents ~4x chat tokens; multi-agent ~15x chat tokens), and why tasks like coding are less parallelizable than research. Use for: when splitting pays off, and the token cost of agent architectures.
- [Article: "Don't Build Multi-Agents" by Walden Yan (Cognition), 2025-06-12](https://cognition.com/blog/dont-build-multi-agents)
  Why splitting work across agents is fragile when subtasks depend on each other's implicit decisions or must stay consistent; rules for sharing full context and agent traces. Use for: arguing when *not* to split, and coordination failures.
