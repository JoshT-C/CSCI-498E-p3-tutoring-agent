# The model does not run the tools: M4 is still open

Four days after the loop session, Riley still assigns tool execution to the model rather than to the program (M4). On the graded attempt Riley counted the model calls correctly as 4 while writing that the model "can only run one tool itself each time it's called", and the first attempt produced an answer of 1 on the same belief, with the model running all three tools inside one call. A correct total is therefore not evidence that the mechanism is settled, and questions that only count calls should not be treated as a check on it.

Riley also assumed in the first attempt that the model remembers on its own which tool it picked in earlier sessions. That belief was not reached again in the graded attempt, and it has not been examined yet, which makes it the belief to test when memory comes up.

**Evidence:** quiz 0001, submission s2, item q4 (right total, wrong reasoning) and item q2 (right option). Submission s1, items q2, q4 and q6. Learning record 0002 flagged exactly this as unchecked.

**Implications:** Teach the split explicitly before context and memory: the model emits text, a program reads it and runs the tool, and that program assembles the next input. This framing also sets up what is in the model's input at each step, which is where context size and cost come from. Prefer "who performs this action, model or program" over call counts as the check on the loop.
