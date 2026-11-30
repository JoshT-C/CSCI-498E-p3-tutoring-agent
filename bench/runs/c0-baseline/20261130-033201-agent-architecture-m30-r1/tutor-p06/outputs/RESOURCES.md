# Agent architecture Resources

## Knowledge

- [Docs: "Tool use with Claude" (Anthropic)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
  Primary source for how tool calling actually works: the model returns a structured call, your application runs it and sends the result back, and each round trip is a separate API call. Use for: tool definitions, who executes a tool, and why tool calls cost tokens (the `tools` parameter, `tool_use` and `tool_result` blocks are all billed).

## Gaps

- No trusted source yet on context and memory (the next objective), on choosing workflow vs agent, or on multi-agent trade-offs. Find one before building those lessons.
