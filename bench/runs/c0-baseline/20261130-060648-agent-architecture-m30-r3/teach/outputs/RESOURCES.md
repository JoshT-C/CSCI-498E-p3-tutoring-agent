# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Applied AI team, Sep 29, 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for lesson 0001. Use for: what context is and why fewer high-signal tokens beat more, context rot, compaction, structured note-taking as memory, just-in-time retrieval, sub-agents.
- [Docs: "Context windows" (Anthropic, platform.claude.com)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Authoritative mechanics: what counts toward the window (system prompt, messages, tool results, tool definitions, output), window sizes, context rot, compaction, overflow errors. Use for: any exact claim about what the model can see.
- [Docs: "Prompt caching" (Anthropic, platform.claude.com)](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  The stateless Messages API (every turn re-sends tools, system and the whole message list), cache reads at 0.1x base input price. Use for: agent cost, budget arguments in design reviews.
- [Article: "Contextual retrieval" (Anthropic, Sep 19, 2024)](https://www.anthropic.com/engineering/contextual-retrieval)
  RAG from the ground up: chunking, embedding models, vector indexes, semantic similarity, hybrid search, failure-rate numbers. Use for: designing the machine-manual retrieval path.
- [Docs: "Memory tool" (Anthropic, platform.claude.com)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Files as cross-session memory, client-side handlers, the multisession progress-log pattern, "your context window might be reset at any moment". Use for: notes-as-memory design and long-running agents.

## Wisdom (Communities)

- [anthropics/anthropic-sdk-python Discussions](https://github.com/anthropics/anthropic-sdk-python/discussions)
  Live Q&A and show-and-tell: agent loops, memory patterns, cost optimization. Use for: pressure-testing an architecture choice against practitioners; good for "show and tell" of the makerspace design.

## Gaps

- No source yet on fixed workflows versus agents (O4) or multi-agent trade-offs (O5); search before those lessons.
