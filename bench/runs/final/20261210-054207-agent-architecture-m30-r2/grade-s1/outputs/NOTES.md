# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
  Quiz 0001 confirmed this, including choosing a step limit as the safeguard against a runaway loop.
- Can say that the model picks a tool from the names and descriptions the program gives it, since it never sees the tool code (quiz 0001 s1, q6).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Still hands the program's work to the model: thinks the model runs tools itself and that one call can do several steps (M4, quiz 0001 s1, q2 and q4), and that the model remembers earlier sessions on its own (M3, q6).
  Open until re-checked; see learning record 0003.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s1 was graded 2026-12-09 (`grades/0001-s1.json`): q1 and q3 correct, q2 and q4 wrong (both M4), q5 and q6 partial (q6 shows M3).
  s2 has not been graded yet; grading it will show whether M4 survived four days of spacing.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
