# Agent Architecture Resources

## Knowledge

- [Article: "How we built our multi-agent research system" (Anthropic)](https://www.anthropic.com/engineering/built-multi-agent-research-system)
  First-hand account of a production multi-agent system: when parallel agents pay off (breadth-first, independent subtasks), the token cost (multi-agent runs about 15x the tokens of a chat), and coordination failure modes. Use for: the "when does splitting pay off" question and cost arguments.
- [Article: "Don't Build Multi-Agents" by Walden Yan (Cognition)](https://cognition.com/blog/dont-build-multi-agents)
  Argues most splits fail because subagents do not share full context and errors compound across handoffs; recommends a single-threaded agent by default. Use for: the case against splitting dependent work.

## Gaps

- No source yet on tokens and the context window: what the model sees at each step, and why cost follows. Needed for the next mission step, context and memory.
- No source yet on retrieval over long manuals, or on fixed workflows versus agents.