# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  The primary source for O3. Use for: treating context as a finite resource, the attention budget, compaction and tool-result clearing, just-in-time retrieval, notes/files as memory.
- [Docs: "Context windows" (Anthropic, Claude platform docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Definition of the context window, what counts toward it, window sizes, context rot, compaction, overflow behavior. Use for: anything about what the model can see in one call.
- [Docs: "Memory tool" (Anthropic, Claude platform docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Files outside the window as memory; the "ASSUME INTERRUPTION" protocol and the multisession pattern. Use for: notes as memory between sessions.
- [Docs: "Token counting" (Anthropic, Claude platform docs)](https://platform.claude.com/docs/en/build-with-claude/token-counting)
  Counting tokens before a call; tool definitions count as input; billing reflects your content. Use for: cost-per-request arithmetic and why tool definitions are not free.
- [Technical report: "Context rot: The effects of noise on long-context LLMs" (Chroma)](https://www.trychroma.com/research/context-rot)
  18 models tested; performance degrades as input length grows, even a single distractor hurts. Use for: arguing that a bigger window is not better memory.
- [Paper: "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" (Lewis et al., 2020)](https://arxiv.org/abs/2005.11401)
  The original RAG paper: parametric plus non-parametric memory. Use for: what retrieval-augmented generation is.

## Wisdom (Communities)

- [The Claude community on Discord](https://discord.com/invite/anthropic)
  Verified invite to the "Claude" server. Use for: showing your makerspace context/memory design and getting practitioner critique.

## Gaps

- No trusted source yet on fixed workflows versus agents (a later mission objective).
- No trusted source yet on multi-agent systems (a later mission objective).
- No good community found for student design teams building campus assistants; Reddit fetches are blocked in this workspace.

## Note for future sessions

- WebSearch returned no results in this workspace on 2026-11-29; direct WebFetch of known documentation URLs works and counts as a verified link.
