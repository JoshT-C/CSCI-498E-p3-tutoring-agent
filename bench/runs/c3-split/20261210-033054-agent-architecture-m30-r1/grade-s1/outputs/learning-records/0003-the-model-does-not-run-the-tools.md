# Riley still credits the model with running the tools (M4)

Quiz 0001 submission s1 settles the question learning record 0002 left open: Riley does not yet see that the program, not the model, runs each tool, and does not yet see that every step of the loop is a separate model call.
Riley chose the option where the assistant opens the booking system itself, and counted one model call for a run with three tool calls, explaining that the model "runs the 3 tools itself".
The same split has to be in place before context and memory make sense, because what the model sees at each step is what the program puts in front of it.

**Evidence:** quiz 0001, submission s1, items q2 and q4, both graded wrong with M4. Item q6 shows a second belief, M3, that the model remembers earlier sessions on its own; its first sentence shows Riley does know that a model picks a tool from the name and description it is given.

**Implications:** Two things are solid and can be treated as known: an agent is a model called in a loop (q1), and a step limit is the safeguard against a stalled loop (q3).
Before teaching retrieval, run the two-column exercise: one column for what the model emits, one for what the program does.
The M3 answer suggests Riley will arrive at the memory session assuming memory is automatic, which is worth pulling apart early in that lesson.
Grading `submissions/s2.json`, taken four days later from memory, will show whether M4 has already cleared on its own.
