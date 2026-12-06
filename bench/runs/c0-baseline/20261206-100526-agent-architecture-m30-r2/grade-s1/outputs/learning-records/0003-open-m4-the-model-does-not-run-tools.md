# Open misconception M4: Riley thinks the model runs the tools itself

Quiz 0001 (submission s1) shows Riley has not yet internalised the division of labour in the loop: the model only outputs a structured request, the program runs each tool, and every step is a separate model call. Riley picked the option where the model "read by opening the booking system on its own" (q2) and counted 1 model call for a three-tool run (q4) — the same M4 belief in both. This should steer the next lesson: make "who does what" explicit before building context and memory on top of the loop.

**Evidence:** Quiz 0001, submission s1, items q2 and q4 (grades/0001-s1.json). Record 0002 had flagged exactly this as not yet checked.

**Implications:** A related open belief appeared in q6 (M3): that the model remembers earlier sessions on its own. The mission's next topic — context and memory — should open by undoing both: the model sees only what the program puts into its input, and it remembers nothing unless the program builds and feeds that memory back in.