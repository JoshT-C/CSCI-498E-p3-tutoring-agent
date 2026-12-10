# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering, Prithvi Rajasekaran et al., Sep 29, 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  The reference text on treating context as a finite resource: attention budget, context rot, compaction, structured note-taking (NOTES.md-style agentic memory), just-in-time retrieval vs pre-prompting, sub-agent isolation. Use for: anything about what to keep in context and how agents remember. Primary source for lesson 0001.
- [Doc: "Context windows" (Claude Platform docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Precise mechanism of the window: every request's system prompt, messages, tool definitions and generated output count toward it; each turn's input and output become part of the next turn's input; overflow behavior; usage reporting; server-side compaction. Use for: what counts toward the window, how context grows across steps, and the cost consequence.
- [Doc: "Memory tool" (Claude Platform docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Memory as files outside the context window, run client-side by your own program: the tool-command set, the "check memory first / record progress / assume interruption" protocol, and the multi-session pattern (initializer session, progress log, end-of-session update). Use for: what an assistant keeps between sessions and how it resumes.
- [Doc: "Conversation state" (OpenAI docs)](https://developers.openai.com/api/docs/guides/conversation-state)
  Provider-neutral confirmation that generation requests are independent and stateless, that the developer resends message history, and that the context window is a per-request token limit covering input, output and reasoning tokens. Use for: the between-steps story without tying it to one vendor.
- [Doc: "Token counting" (Claude Platform docs)](https://platform.claude.com/docs/en/build-with-claude/token-counting)
  Counting tokens before a request; counts are estimates and model-specific (models from Opus 4.7 on tokenize the same text into roughly 30% more tokens, so recount against the model you will use). Use for: the cost-estimation footnote in token/cost lessons. Note: this page gives no characters-per-token rule.
- [Doc: "Prompt caching" (Claude Platform docs)](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  Cache reads cost 0.1 times the base input price; cached prefixes still occupy the window. Use for: the cost footnote; never as a way to make context "free" or smaller.
- [Blog post: "LLM Powered Autonomous Agents" by Lilian Weng (Jun 23, 2023)](https://lilianweng.github.io/posts/2023-06-23-agent/)
  The widely cited agent survey. Memory section maps short-term memory to the in-context window and long-term memory to an external vector store, explains embedding nearest-neighbor retrieval (ANN), and warns that retrieval is approximate and weaker than full attention. Use for: the memory taxonomy and how retrieval actually works.

## Wisdom (Communities)

- [OpenAI Developer Community](https://community.openai.com/)
  Active message board of builders using LLM APIs, with an API category; provider-specific but the architecture questions transfer. Use for: asking how others structure agent state, memory and context for cost.

## Gaps

- No provider-neutral community link yet for agent architecture discussion; the OpenAI forum is vendor-specific, and community preferences are not yet recorded in NOTES.md.
