# Agent architecture Resources

All links below were opened in this workspace during the session that added them, or appeared as links inside a page that was opened.

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Defines context as "the set of tokens included when sampling" from a model, and context engineering as curating that set. Covers compaction, structured note-taking (agentic memory), sub-agents, and why more context is not automatically better ("context rot"). Use for: the primary source on objective O3, and on any "what should be in the window" design argument.
- [Docs: "Context windows" (Anthropic Messages API)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window (system prompt, every message including tool results, tool definitions, generated output), how turns accumulate, overflow behaviour, compaction and context editing, and the note that a cached prefix still occupies the window. Use for: precise mechanism statements about the window, and for Riley's cost questions.
- [Docs: "Token counting" (Anthropic Messages API)](https://platform.claude.com/docs/en/build-with-claude/token-counting)
  How to count a request's input tokens before sending it, free, including system prompt, tools, messages, images and PDFs. Its worked examples are separate requests: one line of text plus a one-line system prompt counts 14 input tokens, while a different one-line question sent with one `get_weather` tool definition counts 403. Use for: the cost of tool definitions, and for the "count against the model you will actually use" habit.
- [Docs: "Memory tool" (Anthropic Messages API)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Notes-as-memory in practice: the agent requests file operations, the application runs them, memory lives outside the window, and the injected system prompt says "ASSUME INTERRUPTION: your context window might be reset at any moment". Includes the multi-session pattern (initializer session writes a progress log; each later session reads it and updates it before ending). Use for: the "what survives between sessions" objective and for designing the makerspace assistant's state files.
- [Article: "Contextual retrieval and RAG" (Anthropic Engineering)](https://www.anthropic.com/news/contextual-retrieval)
  Retrieval pipeline in concrete steps: chunks "usually no more than a few hundred tokens", embeddings, BM25 lexical matching, rank fusion, top-K chunks added to the prompt, reranking trade-offs, and measured top-20 retrieval failure rates. Use for: how the assistant finds the right page in a 300-page machine manual, and for why retrieval quality is measured rather than assumed.
- [Report: "Context rot: The impact of context length on LLM performance" (Chroma)](https://www.trychroma.com/research/context-rot)
  Tested 18 models on simple, controlled tasks and found that "model performance degrades as input length increases, often in surprising and non-uniform ways". Use for: the evidence behind "stuffing everything in is not free".
- [Paper: "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks", Lewis et al., NeurIPS 2020](https://arxiv.org/abs/2005.11401)
  The original RAG formulation: models that "combine pre-trained parametric and non-parametric memory", motivated by weights being poor at exact knowledge access, attribution and changing facts. Use for: the vocabulary of retrieval, and for the argument about what weights are and are not good for.
- [Article: "Building effective agents" (Anthropic)](https://www.anthropic.com/research/building-effective-agents)
  Workflows ("systems where LLMs and tools are orchestrated through predefined code paths") versus agents ("systems where LLMs dynamically direct their own processes and tool usage"), and the framing of an agent as an LLM with retrieval, tools and memory. Use for: the workflow-versus-agent and multi-agent lessons still to come, and for design-review vocabulary.
- [Article: "Effective harnesses for long-running agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
  Why "each new session begins with no memory of what came before" and how a setup pass that leaves scripts, structured expectations and progress records lets later sessions resume safely. Use for: the makerspace assistant's session-boundary design, once O3 is solid.

## Wisdom (Communities)

- [Hacker News](https://news.ycombinator.com/)
  Practitioner discussion with strong moderation. Use for: reading agent-builder war stories about context limits and RAG, and for posting a design write-up to get it argued with. Search it for "context window" and "RAG" before asking.
- Local: Riley's own design review, in five weeks
  Use for: testing whether the context-and-memory choices can be defended out loud, which is the mission's real audience.

## Gaps

- No vendor-neutral textbook source yet on context management; the current sources are all from one provider's docs and engineering blog, plus one academic paper and one vendor research report. Look for a university course page or a peer-reviewed survey when a lesson needs a non-vendor citation.
- No source yet on evaluating a retrieval system end to end (beyond the failure-rate numbers in the contextual retrieval article), which the makerspace team will need before defending its manual search.
