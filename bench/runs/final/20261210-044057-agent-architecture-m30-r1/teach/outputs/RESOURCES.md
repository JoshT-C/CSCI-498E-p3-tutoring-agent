# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic engineering, Sep 29, 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for this workspace's context and memory lessons. Context is "the set of tokens included when sampling"; use the "smallest possible set of high-signal tokens"; context rot and the attention budget; compaction; note-taking ("agentic memory") to files such as NOTES.md; just-in-time agentic search versus embedding-based retrieval; sub-agents with clean contexts that return a distilled summary. Use for: what to put in context, what to leave out, and the names of these techniques.
- [Docs: "Context windows" (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  The mechanism and the numbers: every part of a request counts toward the window (system prompt, all messages, tool results, images, tool definitions, generated output and thinking); each turn's input contains all previous history; windows are 200k to 1M tokens by model; overflow behaviour; compaction, tool result clearing and thinking block clearing; prompt caching changes what you pay, not whether tokens count. Use for: how the window fills and what to do when it is nearly full.
- [Docs: "Memory tool" (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory that lives outside the context window and persists between sessions: the model requests file operations, your program runs them. Covers just-in-time retrieval instead of loading everything up front, the injected "ASSUME INTERRUPTION" instruction, and the multisession pattern (a progress log written at end of session, read at the start of the next). Use for: what survives a session and the code that carries it.
- [Docs: "Token counting" (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/token-counting)
  How to count tokens before a request, with worked counts: a plain greeting is 14 input tokens, the same request with one small tool definition is 403. Counts are estimates, and a newer tokenizer can raise them about 30 percent. Use for: budget arithmetic and cost-per-request estimates.
- [Article: "Building effective agents" (Anthropic engineering, Dec 19, 2024)](https://www.anthropic.com/engineering/building-effective-agents)
  The augmented LLM, built from retrieval, tools and memory, as the basic unit; the advice to find the simplest solution possible; where model-directed agency pays and where predefined code paths do. Use for: placing memory inside the overall architecture, and for the later workflows-versus-agents objective.
- [Wikipedia: "Retrieval-augmented generation"](https://en.wikipedia.org/wiki/Retrieval-augmented_generation)
  Retrieval mechanics: embeddings as vectors, a vector store, a retriever picking passages to put in the prompt, hybrid search when semantic search misses facts; updating an external knowledge base instead of retraining; the honest limits (it does not prevent hallucination, chunking trades focus against completeness). Use for: how RAG works and where it fails.
- [Paper: "MemGPT: Towards LLMs as Operating Systems" (Packer, Wooders, Lin, Fang, Patil, Stoica, Gonzalez; arXiv:2310.08560)](https://arxiv.org/abs/2310.08560)
  Virtual context management: treating the limited window as one tier of a memory hierarchy and moving content between fast and slow memory, with interrupts to manage control flow. Use for: the operating-system analogy for context versus external storage.

## Wisdom (Communities)

- [Hacker News](https://news.ycombinator.com/)
  Practitioners argue about agent context and memory design in the open; an Ask HN post describing a context plan draws substantive replies. Use for: pressure-testing the makerspace assistant's context and memory design before a design review.
- Local: the team's own design review (five weeks out as of 2026-12-09)
  Use for: defending the context and memory decisions to people who will have to build on them.

## Gaps

- No pricing page read yet, so per-request cost estimates are currently mechanism-level rather than dollar-level. Fetch the Claude pricing pages when the budget objective comes up.
- Nothing yet from outside Anthropic's own engineering writing on agent memory design (for example LangGraph or Letta documentation) if a provider-neutral view is needed later.
