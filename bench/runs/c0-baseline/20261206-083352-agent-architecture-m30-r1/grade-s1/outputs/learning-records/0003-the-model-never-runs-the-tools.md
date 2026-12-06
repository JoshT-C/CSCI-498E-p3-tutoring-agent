# Still open: the model writes requests; the program runs the tools

Quiz 0001 (submission s1) confirms what record 0002 left unchecked: Riley does not yet see that the model only ever writes text — a tool request or the final answer — and that the program runs each tool between separate model calls; Riley picked "the model opened the booking system itself" (q2) and counted a four-call run as one call (q4), both showing M4. The loop's structure and the need for a stopping condition are solid (q1, q3 correct). The same submission also surfaced M3 inside an otherwise correct answer (q6): the belief that the model remembers earlier sessions on its own.

**Evidence:** Quiz 0001, submission s1, items q2 and q4 (M4), q6 (M3); q1 and q3 correct. Grades in `grades/0001-s1.json`.

**Implications:** Reinforce "the program runs the tools; every step is its own model call" before or alongside the context-and-memory lesson, e.g. by tracing a request on paper and marking every call. M3 feeds directly into the upcoming memory material: memory between sessions is built by the program saving and re-sending, never by the model.