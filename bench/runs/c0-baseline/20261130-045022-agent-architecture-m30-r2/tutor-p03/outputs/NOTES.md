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
- Holds M3: that a language model remembers earlier conversations on its own, so the assistant would remember each student automatically. Stated unprompted on 2026-11-29; corrected in chat the same day (models are stateless; memory is your program storing notes between sessions and re-supplying them in the model's input). Correction not yet confirmed by Riley — check next session before building on it.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
- Riley is now reasoning ahead about the assistant's behavior on their own (asked unprompted about cross-session memory on 2026-11-29), so the context-and-memory lesson is well timed: they have a concrete question they want answered. When writing it, answer their example directly — a per-student note stored between visits and re-supplied when the student returns — and fold in tokens and cost, which they asked about obliquely and still cannot define.
