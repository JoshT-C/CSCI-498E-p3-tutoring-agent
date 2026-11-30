# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- What makes a system an agent rather than a bigger model or a longer prompt, and that a step limit is the safeguard for an agent stuck looping (quiz 0001 s1, q1 and q3).
- How the model picks a tool: from the descriptions - name and what it does - that the program gives it (quiz 0001 s1, q6, first half).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Does not yet see that the program, not the model, runs each tool, and that every step is a separate model call - M4 showed in quiz 0001 s1, q2 and q4 (learning record 0003).
- Thinks the model remembers earlier sessions on its own - M3, quiz 0001 s1, q6. Relevant to the memory topic coming next: memory has to be built explicitly.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s1 is now graded (`grades/0001-s1.json`: 2 correct, 2 partial, 2 wrong - loop structure solid, M4 confirmed). s2 is still ungraded; grade it next and compare, since it was taken from memory four days later.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
