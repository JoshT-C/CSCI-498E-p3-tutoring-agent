# Agent architecture resources

## Knowledge

- [Docs: "Context windows" (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What the context window is, that each request only sees the text re-sent in it, and what counts toward it (system prompt, messages, tool definitions, output). Use for: context limits, context rot, why re-sent history is billed input tokens.
- [Docs: "Memory tool" (Anthropic)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  How memory across conversations is built: the model requests file operations, the application runs them against storage it controls. Use for: what the assistant saves between sessions and how it reads it back on demand.

## Wisdom (Communities)

- None curated yet. Add a practitioner community when the first context-and-memory lesson has been taught.

## Gaps

- No community source yet for design-review judgment on agent architectures.
- No source read yet on workflows versus agents, or multi-agent trade-offs (later mission objectives).
