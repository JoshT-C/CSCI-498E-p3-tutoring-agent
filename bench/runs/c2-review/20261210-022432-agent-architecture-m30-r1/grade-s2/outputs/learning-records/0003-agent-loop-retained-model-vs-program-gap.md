# The agent loop survived spaced recall; the model-versus-program seam is the open gap

Four days after the loop was taught, Riley rebuilt its core from memory: the loop makes the agent, each step is its own model call, and tool results return as the model's next input. What is not settled is who does what: Riley still writes that the model runs the tools (M4, in q4's stated reason) and assumed a repeating run ends on its own without a program-set limit (M6, q3). Future lessons can treat the loop itself as durable ground for context and memory.

**Evidence:** Quiz 0001 submission s2, graded in `grades/0001-s2.json`: q1 and q5 correct, q2 correct after being wrong on s1, q4 the right count with M4 reasoning, q3 wrong (M6), q6 partial on tool descriptions.

**Implications:** This closes the open questions in record 0002: separate model calls are understood, the tool-executor idea is only half held. The model/program division of labor needs reinforcement in every upcoming lesson, not a reteach. q6 also regressed to name-only tool choice, so the assigned tool-description writing practice should come before the design review in five weeks.
