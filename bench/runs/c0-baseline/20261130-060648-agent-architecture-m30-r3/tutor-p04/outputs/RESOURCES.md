# Agent architecture Resources

## Knowledge

- [Article: "Building effective agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/building-effective-agents)
  Framework for workflows vs agents; recommends the simplest solution that works, and notes agentic systems trade latency and cost for performance, with a risk of compounding errors. Use for: the workflows-versus-agents objective and defending a simple design at reviews.
- [Article: "How we built our multi-agent research system" (Anthropic Engineering)](https://www.anthropic.com/engineering/built-multi-agent-research-system)
  Field report on when multi-agent pays off: breadth-first tasks that parallelize (+90.2% over a single agent on their internal research eval) at about 15x chat-level token use. Use for: the cost/benefit argument for or against splitting, and token economics.
- [Article: "Don't Build Multi-Agents" (Cognition)](https://cognition.com/blog/dont-build-multi-agents)
  The counter-case: parallel agents make conflicting implicit decisions because context cannot be shared fully between them. Use for: why coupled, sequential tasks like a booking flow are a poor fit for splitting.

## Gaps

- No source yet on context and memory (the next mission objective): retrieval from long documents and remembering between sessions.
