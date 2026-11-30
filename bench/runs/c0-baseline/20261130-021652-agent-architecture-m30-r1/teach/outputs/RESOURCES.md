# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  The best single treatment of O3: context as a finite resource, context rot, compaction, structured note-taking, sub-agent summaries, just-in-time retrieval. Use for: any "what should be in the window" design argument.
- [Docs: "Context windows" (Claude API)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Precise definition; everything in the request counts and is billed; sizes (200k-1M by model); overflow errors; pointers to compaction and context editing. Use for: exact facts about the window and cost accounting.
- [Docs: "Memory tool" (Claude API)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory across conversations, client-side handlers, the "assume interruption" protocol, and the multisession progress-log pattern. Use for: designing the makerspace assistant's between-sessions memory.
- [Docs: "Compaction overview" (Claude API)](https://platform.claude.com/docs/en/build-with-claude/compaction)
  Server-side summarization of older turns; on-demand vs threshold compaction. Use for: keeping one long agent session inside the window.
- [Docs: "Prompt caching" (Claude API)](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  Cached prefixes read at ~0.1x base input price; does not change what occupies the window. Use for: the cost-per-request argument in design reviews.
- [Article: "Contextual retrieval" (Anthropic)](https://www.anthropic.com/news/contextual-retrieval)
  RAG pipeline: chunking, embeddings, contextual chunks, hybrid BM25 + embeddings, reranking, with measured failure-rate reductions. Use for: how the assistant finds the right page in a long manual.

## Wisdom (Communities)

- [LangChain Forum](https://forum.langchain.com)
  Active forum with general agentic-app discussion (tool-agnostic in practice). Use for: posting the makerspace context/memory design and getting practitioner critique.

## Gaps

- No source yet for O4 (fixed workflows vs agents) or O5/O6 (multi-agent trade-offs); find high-trust material before those lessons.
- No community preference recorded from Riley yet; respect any wish to skip communities by noting it here.
