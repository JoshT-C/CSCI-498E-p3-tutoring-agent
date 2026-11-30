# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  The primary source for O3: defines context engineering, "context rot" and the attention budget, and covers compaction, structured note-taking (agentic memory) and just-in-time retrieval. Use for: anything about curating what goes into an agent's context.
- [Docs: "Context windows" (Claude platform docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Defines the context window, what counts toward it (system prompt, messages, tool results, tool definitions, output), the per-turn input/output flow, sizes by model, overflow behavior, compaction and context editing. Use for: the mechanics of the window and of long conversations.
- [Docs: "Memory tool" (Claude platform docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory across conversations: the agent requests client-side file operations, and the multisession pattern for resuming work in a new session. Use for: notes-as-memory and cross-session recovery.
- [Docs: "Token counting" (Claude platform docs)](https://platform.claude.com/docs/en/build-with-claude/token-counting)
  Counting a request's input tokens before sending it, for cost, rate limits and fitting the window. Use for: budget work and sizing prompts.
- [Paper: "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" by Lewis et al. (2020)](https://arxiv.org/abs/2005.11401)
  The original RAG paper: combining parametric (model) and non-parametric (document index) memory. Use for: the research origin of retrieval as external memory.

## Wisdom (Communities)

- Local: Riley's senior design team, and the design review in five weeks
  Use for: pressure-testing architecture choices (context, memory, cost) with real stakeholders. Riley prefers this team setting to joining online communities so far.

## Gaps

- No source yet chosen for O4 (workflows versus agents) or O5 (multi-agent trade-offs). Anthropic's "Building effective agents" article is the likely fit; open and read it before teaching those.
