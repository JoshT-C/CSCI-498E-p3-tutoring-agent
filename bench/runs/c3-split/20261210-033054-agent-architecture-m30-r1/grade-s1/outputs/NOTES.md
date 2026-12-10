# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Confirmed by quiz 0001 s1: a system is an agent because of that loop, not a longer prompt or a bigger model (q1), and a step limit is the safeguard when the loop stalls (q3).
- How the model picks a tool: from the tool names and descriptions the program gives it (q6, first sentence). Terms Riley uses correctly now have entries in `GLOSSARY.md`.

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Still holds M4, that the model runs the tools itself: quiz 0001 s1 chose the option where the assistant opens the booking system on its own (q2) and counted one model call for a run with three tool calls (q4). See learning record 0003.
- Still holds M3, that the model remembers earlier sessions on its own (q6), which will matter in the memory lesson.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s1 is graded in `grades/0001-s1.json` (2026-12-09): 2 correct, 2 partial, 2 wrong, with M4 on q2 and q4 and M3 on q6.
  s2 is still ungraded; grade it next, since it is the evidence on whether M4 cleared after four days.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
