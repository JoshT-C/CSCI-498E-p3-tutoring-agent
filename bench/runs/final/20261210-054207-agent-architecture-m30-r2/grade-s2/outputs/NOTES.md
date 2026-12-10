# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- The loop held on spaced recall: quiz 0001 s2, four days later, q1, q2 and q5 right from memory, including why the tool result goes back into the model's input (learning record 0003).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Still says the model runs tools itself (M4), and picks a tool "by the name" without a description (learning record 0003).
- Expects a stuck loop to eventually succeed on its own (M6): chose "no change" for a 40-step stuck agent run (learning record 0004).
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s2 was graded 2026-12-09 (`grades/0001-s2.json`): three correct, two partial, one wrong.
  s1 (the same-day attempt) is still ungraded; it would show how much of the M4 gap predates the session.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
