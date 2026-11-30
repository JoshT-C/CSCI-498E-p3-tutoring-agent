# The model does not run tools or remember on its own (M4, M3 to work on)

On quiz 0001, Riley twice gave the model powers the program has: opening the booking system itself (q2) and running three tools inside a single model call (q4) - both showing M4 - and claimed the model remembers which tool it picked in earlier sessions on its own (q6), showing M3. The loop structure itself is solid: the agent definition (q1) and the step-limit safeguard (q3) were both right, which closes the open question in learning record 0002 about whether Riley sees that the program, not the model, runs each step.

**Evidence:** quiz 0001, submission s1, items q2, q4 and q6 wrong or partial on the model/program boundary; q1 and q3 correct.

**Implications:** Keep the boundary explicit in every upcoming lesson: the model outputs text (including tool requests), the program runs tools, makes the next call, and manages memory. The context-and-memory lesson should start from this line, and cost per request follows naturally from it - each tool result means another model call.
