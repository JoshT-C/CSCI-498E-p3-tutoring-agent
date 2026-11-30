# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- What makes a system an agent is the loop, not a longer prompt, a bigger model or automatic memory; a step limit is the safeguard against a looping agent (quiz 0001 s1, q1 and q3; learning record 0003).
- The model picks a tool from the list of names and descriptions the program gives it (quiz 0001 s1, q6).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Does not yet see that the program, not the model, runs each tool and that every tool result triggers a new model call; in s1 this shows as M4 (q2, q4, learning record 0004).
- Assumes the model remembers earlier sessions on its own; in s1 this shows as M3 (q6).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s1 was graded 2026-11-29 (`grades/0001-s1.json`): loop structure solid, but M4 (the model runs its own tools) and M3 (automatic memory of earlier sessions) are open.
  s2 has not been graded yet; grading it will show whether M4 closed with the gap.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
