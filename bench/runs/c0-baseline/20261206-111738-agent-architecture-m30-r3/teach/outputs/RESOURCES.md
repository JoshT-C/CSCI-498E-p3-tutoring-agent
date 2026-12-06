# Agent Architecture Resources

## Knowledge

- [Docs: Context windows (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  The reference for what a model sees per call: the context window's definition, what counts toward it (system prompt, tool definitions, every message and tool result, the model's output), window sizes by model, the "prompt is too long" overflow error, compaction and context rot. Use for: anything about what belongs in a request, window limits, and cost per call.
- [Article: Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Builder's guide: the smallest set of high-signal tokens, just-in-time retrieval and progressive disclosure, structured note-taking, compaction, and sub-agents. Use for: deciding what goes into the makerspace assistant's context for a specific feature, and for the design-review argument about context curation.
- [Docs: Memory tool (Anthropic)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Cross-session memory as client-side file operations: memory files persist between sessions, "Memory lives entirely in your application," and the multisession pattern where each session resumes from the state the last recorded. Use for: designing what the assistant stores between student visits and how a new session resumes.
- [Docs: Token counting (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/token-counting)
  Count the tokens in a request before sending it, to manage cost and rate limits and fit prompts to a target length. Use for: budgeting a request or checking whether retrieved manual pages fit alongside the history.
- [Post: LLM Powered Autonomous Agents (Lilian Weng)](https://lilianweng.github.io/posts/2023-06-23-agent/)
  The classic framing of an agent as model plus planning, memory and tools; short-term memory as the context window, long-term memory as an external vector store with fast retrieval. Use for: the big picture of agent memory and retrieval design.

## Wisdom (Communities)

- [Hacker News](https://news.ycombinator.com/)
  High-traffic technology community with frequent agent-architecture discussion. Use for: posting a context or memory design decision and asking for critique before the design review.

## Gaps

- No curated sources yet for fixed workflows versus agents, or for multi-agent systems (later mission success criteria). Find and read them when those lessons are planned.