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
  Signals from the ungraded answers: both still assume the model runs tools itself (M4), and s1's q6 adds that it "remembers on its own which tool it picked for questions like that in earlier sessions" (M3).
  Lesson 0001 targets M3 and M2 head-on; grade the submissions when Riley asks.
- Lesson 0001 (context and memory, O3) was written 2026-12-06, with quiz 0002 and its key ready but not yet taken, and a cheat sheet at `cheatsheets/context-and-memory.html`.
- Misconception ids in use: M1 (quiz 0001 q1), M3 (the assistant remembers past conversations on its own), M4 (the model runs tools itself), M6 (an agent needs no stopping condition).
  New in lesson 0001 and quiz 0002: M2 — the context window persists, or the model keeps what it has seen, between calls or sessions; M5 — training data and context are blurred: a conversation updates training, or what is not in training cannot be used.
- Next in the mission: fixed workflows versus agents, then multi-agent systems (MISSION.md success criteria 4 and 5).
  Whether context and memory stuck is unknown until quiz 0002 is graded.
