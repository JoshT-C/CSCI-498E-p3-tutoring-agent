# The agent loop and its feedback step survived four days of spacing

Quizzed from memory four days after the agent-loop session, Riley still identified what makes a system an agent (the act-decide-repeat loop), what the model outputs when it calls a tool (a structured request naming the tool and arguments), and explained the feedback step in their own words: the tool result goes back in as the model's next input, "like a reply in a group chat". This closes the open question in learning record 0002 about whether Riley sees the result going back to the model, and shows storage strength, not just in-the-moment recall.

**Evidence:** quiz 0001, submission s2, items q1, q2 and q5.

**Implications:** Two items from record 0002 are still open. Riley's correct call count in q4 rests on the reasoning that the model *runs* the tools itself (M4), and q3 chose "let it run longer" over a step limit (M6), so the context-and-memory lesson should start by making the model/program boundary and the stopping condition explicit. Riley also thinks the model picks tools by their names alone (q6); tool descriptions are worth an explicit pass.
