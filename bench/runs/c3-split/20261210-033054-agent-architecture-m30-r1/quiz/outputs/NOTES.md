# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
- Quiz 0002 (workflows versus agents, O4) was written on 2026-12-09 and not taken yet. It is ahead of the lessons: no lesson on O4 exists, so it reads as a check of the objective itself. `review-records/0002-quiz.md` records what its two review passes changed.
- Misconception ids new in `keys/0002.json`: M7 (the more autonomous design is automatically the better or cheaper one), M8 (a workflow cannot call a model, so any model-using design is an agent), M9 (a workflow written in code cannot be changed). M1, M3, M4 and M6 keep the meanings in `keys/0001.json`; M2 and M5 are unused in this workspace.
