# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Taught 2026-12-06, not yet verified (lesson 0001; quiz 0002 ready, no submission yet): tokens and the context window; the program resends the whole context at every step; nothing persists between sessions unless the program saves and re-sends it; retrieval and notes as memory.

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost. (Taught in lesson 0001 on 2026-12-06; understanding unverified until quiz 0002 is graded.)
- Has not met workflows versus agents or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Context and memory (O3) was next in the mission, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits. Lesson 0001 and quiz 0002 were written on 2026-12-06; cheat sheet `cheatsheets/context-and-memory.html` and `RESOURCES.md` came with it.
- Misconception ids now in use: M1, M3, M4, M6 (keys/0001.json); keys/0002.json introduces M7 (the model remembers or learns on its own), M8 (bigger context is better / the window keeps everything), M9 (training data supplies specific current documents, e.g. our manuals). Reuse these ids; do not invent new ones for them.
- Next: grade quiz 0001's s1/s2 when Riley hands them in (or offer them as spaced practice), and quiz 0002 for retrieval practice on O3. After O3 is verified, the mission points at tool descriptions in code or workflows versus agents — Riley's choice.
