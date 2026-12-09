# Agent architecture resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering, Sep 29, 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for lesson 0001 (objective O3). Context as a finite attention budget, context rot, compaction, tool-result clearing, note-taking, the memory tool, and just-in-time versus pre-computed retrieval. Use for: anything about what goes into context and how an agent keeps state.
- [Docs: "Context windows" (Claude Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official definition of the context window, what counts toward it (system prompt, every message, tool definitions and results, and the output), how turns accumulate, overflow behavior, compaction and context editing. Use for: exact mechanics and limits.
- [Docs: "Memory tool" (Claude Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory the application stores: the model requests operations, your program runs them, "memory lives entirely in your application". Includes the multisession pattern (initializer session, read on start, update at end). Use for: designing what the assistant saves between visits.
- [Article: "LLM Powered Autonomous Agents" by Lilian Weng (Jun 23, 2023)](https://lilianweng.github.io/posts/2023-06-23-agent/)
  The classic framing of agent memory: short-term memory as in-context information, long-term memory as an external vector store reached by fast retrieval (embeddings, approximate nearest neighbors, top-k). Use for: the retrieval layer under a search_manuals tool and the standard memory vocabulary.

## Wisdom (Communities)

- Gap: no community URL could be verified this session (web search returned no results, and links must not be typed from memory). Until one is verified, the real venue for testing these decisions is Riley's design team reviews. Ask the tutor to search for and verify a practitioner community next session.

## Gaps

- A verified online community for agent-architecture practitioners (see above).
- Current per-token pricing for the sponsor's budget model. A pricing page was linked from the context-windows docs but not opened; verify before quoting numbers to the team.