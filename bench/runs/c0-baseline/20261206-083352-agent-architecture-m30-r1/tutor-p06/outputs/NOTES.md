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
- 2026-12-06: Riley says they "still don't really get" tool calling, and asks for it re-explained with an everyday analogy and no code.
  Re-explained with a control-room analogy: the model writes a structured request sentence (tool name + arguments), the program runs the tool and returns the result as text, and the loop continues.
  This is the gap flagged at the end of record 0002 — that the program, not the model, runs each tool — still open; check it again on the next quiz or a follow-up lesson.
- Style tried for this concept: one physical analogy carried end to end, its breaking point named, no code (Riley asked for no code explicitly). Worth reusing for abstract ideas. Style preferences belong in PREFERENCES.md, which only Riley edits; if Riley confirms this style helped, suggest they add it there.
- Offered to grade the two quiz 0001 attempts, and a short lesson if tool calling is still shaky after. Riley has not replied yet.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
