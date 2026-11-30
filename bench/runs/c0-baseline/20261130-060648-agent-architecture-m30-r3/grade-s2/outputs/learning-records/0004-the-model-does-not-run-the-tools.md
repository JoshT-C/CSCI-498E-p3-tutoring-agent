# M4, that the model runs the tools itself, still shows in Riley's reasoning

Riley's q4 answer had the right model-call count but explained it as "the model can only run one tool itself each time it's called", so M4 is resurfacing in reasoning even though q2 shows Riley can state the correct division of labour: the model outputs a request, the program runs the tool. This needs keeping in front of Riley rather than a full reteach.

**Evidence:** quiz 0001, submission s2, item q4 graded partial with M4 (grades/0001-s2.json).

**Implications:** In the context-and-memory lesson and any tool-writing practice, keep the line "the model asks, the program runs" explicit. Two related items are still open from the same submission: q3 shows M6, that an agent needs no stopping condition, and q6 is partial because Riley thinks the model picks a tool by its name alone, not from the description; Riley has been asked to write a real tool description as practice.
