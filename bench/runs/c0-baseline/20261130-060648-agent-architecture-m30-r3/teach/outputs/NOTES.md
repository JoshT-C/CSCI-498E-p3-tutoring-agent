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

## Named misconceptions (workspace ids)
- M3: that the assistant automatically remembers earlier conversations; really the program re-sends saved history (used in key 0001; targeted in lesson 0001 and quiz 0002).
- M7: that the model remembers earlier steps the way a person does, rather than the program re-sending the transcript each stateless call (new in lesson 0001 / key 0002).
- M8: that more context is always better and a bigger window means a better assistant, ignoring context rot and per-token cost (new in lesson 0001 / key 0002).
- M1, M4 and M6 appear in key 0001's distractors (M4 = the model runs tools itself; M6 = an agent needs no stopping condition).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Lesson 0001 (`lessons/0001-context-and-memory.html`, O3, 30 min) taught context windows, between-steps vs between-sessions memory, retrieval and notes, all on the makerspace examples; cheat sheet at `cheatsheets/context-and-memory.html`.
  Quiz 0002 + key written on the same objective; Riley has not taken it yet.
  Sources in `RESOURCES.md`; primary is Anthropic's "Effective context engineering for AI agents".
- Riley has been *exposed* to token, context window, context rot, stateless, RAG, embedding, compaction and notes/memory as memory, but has shown none of it yet; do not treat as known until a quiz or chat shows it.
- Next in the mission after O3 is confirmed: fixed workflow versus agent (O4), then multi-agent (O5); RESOURCES.md has a Gaps note for both.
