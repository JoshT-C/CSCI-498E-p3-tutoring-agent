# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Heard "token" and "context window" without being able to say what they limit or why they affect cost; lesson 0001 (2026-12-09) taught both, still unchecked by retrieval.
- Met memory, file-based notes and retrieval for the first time in lesson 0001; nothing yet shows whether the two mechanisms (re-sent history, empty window) held.
- Has not met workflows versus agents, sub-agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Lesson 0001, "The context window and memory" (`lessons/0001-context-window-and-memory.html`), taught objective O3 on 2026-12-09: what one call carries and costs in tokens, tool result clearing and compaction, why a bigger window is not better memory, files and end-of-session logs as memory between sessions, and retrieval instead of pasting a manual. Its win is the four-decision context and memory plan, and section 9 asks Riley to write one for a 3D-printer booking. No learning record yet: O3 was covered, not shown.
- Quiz 0002 (`quizzes/0002.json`, key `keys/0002.json`) is on O3: where the transcript lives between steps, one call's token arithmetic including what tool-result clearing takes out, what has to be true of a saved note before the model can use it, the hybrid-search fix for a semantic retrieval miss, and what a larger window buys. Rewritten once after a blind solve caught a wrong value in the key; `review-records/0001-lesson.md` has the details. No submission yet, so the four new misconception ids below are the lesson's claims, not evidence about Riley.
- New misconception ids in use, from lesson 0001's boxes and quiz 0002's distractors: M7 that only the new message is paid for, so history is already paid for; M8 that a bigger context window means better recall; M9 that the model remembers a conversation like a person and learned from it; M10 that memory means keeping everything in the window. Earlier ids stay open: M1, M3, M4, M6.
- `cheatsheets/context-window-and-memory.md` is the lookup copy of the terms and the four decisions. `GLOSSARY.md` does not exist yet: move a term there when Riley uses it correctly.
- Cost claims stop at tokens, because no pricing page has been read (`RESOURCES.md` Gaps). Dollar arithmetic waits for the budget objective.
- Deliberately not taught yet: sub-agents with clean contexts (one aside in lesson 0001), workflows versus agents, multi-agent systems, thinking-block clearing, prompt caching beyond one line.
- Riley's team design review lands around 2027-01-13 (five weeks from 2026-12-09), so keep pointing lessons at artefacts that survive a review, such as the four-decision plan.
- Next in the mission: a hands-on objective, since Riley has still never called a model from code, then the budget objective once a pricing source is read. Grading submissions s1 and s2 of quiz 0001 is still owed, whenever Riley asks.
