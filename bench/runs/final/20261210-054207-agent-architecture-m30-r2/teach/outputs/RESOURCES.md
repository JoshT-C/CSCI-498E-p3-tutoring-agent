# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Defines context as "the set of tokens included when sampling from a large-language model"; covers the attention budget and n-squared pairwise attention, context rot, compaction ("summarizing its contents, and reinitiating a new context window with the summary"), tool result clearing, structured note-taking (NOTES.md-style memory files), just-in-time retrieval with lightweight identifiers, and sub-agent context isolation. Use for: anything about what to put in context and how to keep it small. Primary source for lesson 0001.
- [Docs: "Context windows" (Claude docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  The context window as "all the text a language model can reference when generating a response" and a "working memory" distinct from training data; everything in the request counts (system prompt, messages, tool results, tool definitions, output); each turn's input is all previous history plus the new message; context rot; compaction, context editing and tool result clearing; overflow behavior; the advice to design state artifacts so new sessions recover fast. Use for: the mechanism of what is kept between steps and what counts toward the limit and the bill.
- [Docs: "Memory tool" (Claude docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  The memory tool: Claude requests file operations on a client-side `/memories` directory and your application executes them, so "files that persist between sessions" let the agent build knowledge "without keeping everything in the context window"; the injected prompt says "ASSUME INTERRUPTION: Your context window might be reset at any moment"; the multisession pattern (progress log, feature list, end-of-session update) is a recovery mechanism. Use for: notes and files as memory across sessions.
- [Docs: "Token counting" (Claude docs)](https://platform.claude.com/docs/en/build-with-claude/token-counting)
  The count-tokens endpoint to size a request before sending it; counts are estimates and "help you proactively manage rate limits and costs"; per-model tokenizers differ by ~30 percent, so measure with the model you plan to use. Use for: tying context size to the team's model budget.
- [Paper: "Cognitive Architectures for Language Agents" (Sumers, Yao, Narasimhan, Griffiths; arXiv 2309.02427)](https://arxiv.org/abs/2309.02427)
  The CoALA framework: language agents organized around separable memory components, a structured action space covering actions on internal memory and on external environments, and a generalized decision-making loop. Use for: the vocabulary of memory as a first-class agent component; grounded terminology (verified from the abstract page).
- [Paper: "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" (Lewis et al.; arXiv 2005.11401)](https://arxiv.org/abs/2005.11401)
  RAG: parametric memory (frozen model weights) combined with explicit non-parametric memory (a dense vector index of passages) accessed by a differentiable retriever; grounding in retrieved text supports provenance and makes invented details less likely; the passage store can be corrected without rebuilding the parametric model. Use for: retrieval as memory that can be updated without retraining.

## Wisdom (Communities)

- [Hacker News](https://news.ycombinator.com/)
  Verified reachable in this session. High-traffic technology discussion site; agent-architecture posts draw practitioner critique. Use for: testing an agent design argument against practitioners, e.g. before a design review.

## Gaps

- No source yet on multi-agent trade-offs (objective: when splitting work across agents pays off); the context-engineering article's sub-agent section is the best start so far.
- No non-Anthropic practitioner source yet for RAG pipelines in production (vector databases, chunking); add one when the retrieval lesson needs depth.
