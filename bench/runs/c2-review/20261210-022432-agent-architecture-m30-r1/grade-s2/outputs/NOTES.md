# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- The loop held up four days later from memory: its structure, one model call per step, and the tool result returning as the model's next input (learning record 0003).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Still writes as if the model runs the tools itself (M4), and chose "leave it running" for a repeating agent, so the need for a stopping condition is not held either (M6). See learning record 0003.
- Currently picks tools by name alone; the tool-description idea was there on the first attempt and dropped by the second.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s2 is graded in `grades/0001-s2.json` (3 correct, 2 partial, 1 wrong); s1 is still ungraded.
  Riley was asked to practice the two-column trace (model output versus program action, ending in what stops the loop) and to write one tool description and test it with the name hidden.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
