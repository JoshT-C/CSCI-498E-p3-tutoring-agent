# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but could not say what they limit or why they affect cost; lesson 0001 (2026-11-29) teaches both, but neither has been checked yet.
- Has not yet shown they can apply memory, retrieval, notes-as-memory; quiz 0002 checks this.
- Has not met workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- 2026-11-29: taught O3 with lesson `lessons/0001-context-and-memory.html` (context window and tokens, statelessness between steps and re-sent history, nothing-kept between sessions, database vs memory files, retrieval/RAG), plus quiz 0002 and `cheatsheets/context-and-memory.html`.
  Primary source: Anthropic's "Effective context engineering for AI agents" (see RESOURCES.md).
- Misconception ids used for O3: M3 (agents automatically remember earlier conversations, reused from key 0001) and new M7 ("a bigger context window makes the agent better"; the 40-step runaway in quiz 0001 q3 suggests Riley is vulnerable to this).
  M4 (the model runs tools itself) also bites on memory files: the program, not the model, performs the file operations.
- Next in the mission after O3 is checked: O4, workflows versus agents.
