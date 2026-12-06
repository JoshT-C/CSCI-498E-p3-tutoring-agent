# Agent architecture resources

Sources for the makerspace-assistant mission: what an agent is, what it sees, and how it remembers.

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Anthropic's applied AI team, Sep 2025. Context as a finite attention budget, context rot, just-in-time retrieval, compaction, structured note-taking and sub-agents on long tasks. Use for: anything about what goes into context, memory between steps and between sessions, and the cost of context. Primary source for lesson 0001.
- [Docs: "Context windows" (Claude Platform docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  The mechanics: what counts toward the window (system prompt, every message and tool result, tool definitions, output), how turns accumulate, window sizes by model, overflow behaviour, compaction and tool-result clearing. Use for: precise claims about context-window behaviour and the API.
- [Docs: "Token counting" (Claude Platform docs)](https://platform.claude.com/docs/en/build-with-claude/token-counting)
  Count the tokens in a request before sending it; the counting endpoint and the usage fields. Use for: budget work — estimating a request's size and cost before you run it.
- [Article: "LLM Powered Autonomous Agents" by Lilian Weng](https://lilianweng.github.io/posts/2023-06-23-agent/)
  Classic survey of agent design; its memory section covers short-term memory as the context window, long-term memory as an external vector store with retrieval, and the analogy to human memory. Use for: memory and retrieval concepts, and the human-memory framing.

## Wisdom (Communities)

- [Hacker News](https://news.ycombinator.com)
  Practitioner discussion; the threads under the articles above are where context-engineering design choices get debated. Use for: testing design-review arguments against real practitioner opinions.

## Gaps

- Model pricing pages: the mission's budget constraint needs per-token prices for whichever model the team picks. Not yet fetched; fetch when the team narrows the model choice.