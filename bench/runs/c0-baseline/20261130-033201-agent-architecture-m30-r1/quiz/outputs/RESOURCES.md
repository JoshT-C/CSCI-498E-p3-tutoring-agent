# Agent architecture Resources

## Knowledge

- [Article: "Building effective agents" (Anthropic engineering blog)](https://www.anthropic.com/engineering/building-effective-agents)
  The source for the workflow/agent distinction: workflows are "systems where LLMs and tools are orchestrated through predefined code paths"; agents are "systems where LLMs dynamically direct their own processes and tool usage." Use for: O4 (who owns the control flow, when a fixed workflow is the better choice), the workflow patterns (prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer), and the cost/latency/predictability trade-off. Primary source for quiz 0002.

## Wisdom (Communities)

- None added yet. Candidates to vet before recommending: Anthropic's developer forum and the r/LocalLLaMA or engineering subreddits' agent threads — check moderation quality first.

## Gaps

- Nothing yet on context windows, tokens and cost (next mission topic: context and memory) — find a trustworthy explainer, ideally from a model provider's own docs, before that lesson.
