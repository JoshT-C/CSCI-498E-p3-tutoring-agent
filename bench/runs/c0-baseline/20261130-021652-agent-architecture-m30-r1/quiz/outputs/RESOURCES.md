# Agent architecture Resources

## Knowledge

- [Article: "Building Effective Agents" by Anthropic (Anthropic Engineering)](https://www.anthropic.com/engineering/building-effective-agents)
  Defines workflows (LLMs and tools orchestrated through predefined code paths) versus agents (LLMs dynamically directing their own processes and tool usage); argues for the simplest solution that works, and notes agents trade cost and latency for flexibility, with compounding errors. Use for: O4 (workflows vs agents, when a fixed workflow is the better choice), and for citing the architecture trade-offs at design reviews.

## Gaps

- No trusted source yet on context and memory (the next objective in the mission): retrieval over long manuals, what to keep in context, what to persist between sessions.
