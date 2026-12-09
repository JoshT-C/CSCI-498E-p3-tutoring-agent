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
- 2026-12-09: taught lesson 0001 (O3, "Context and memory: what your agent knows, and for how long"), 30 minutes, built on the Anthropic context-engineering article as primary source.
  Covers: the context window and tokens, history resending between steps (compaction, tool result clearing), empty starts between sessions and the save/reload pattern, retrieval (pre-computed vs just-in-time) and the stuffing exception, notes as memory and the system-of-record rule.
  Cheat sheet 0001 written alongside it. Quiz 0002 and its key are written and ready; Riley has not taken it yet.
  No learning record written yet: the lesson is delivered but Riley has shown no new understanding to evidence one. Grade quiz 0002 (and quiz 0001's two submissions) when Riley hands them in.
- RESOURCES.md created with four verified sources (Anthropic context-engineering article, context-windows docs, memory-tool docs, Lilian Weng's agent survey).
  Gap: no community link verified this session because web search returned nothing; look for one next session.
