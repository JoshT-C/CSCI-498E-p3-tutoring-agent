# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but could not say what they limit or why they affect cost; taught 2026-11-29 in lesson 0001 (O3), not yet demonstrated.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Misconceptions (ids shared across the workspace)
- M1: a longer, more detailed prompt, not the loop, is what makes an agent (from key 0001).
- M3: agents automatically remember earlier conversations (from key 0001; revisited in lesson 0001, section 3).
- M4: the model runs the tools itself (from key 0001; memory writes are tool calls too - reinforced in lesson 0001, section 5).
- M6: an agent needs no stopping condition (from key 0001).
- M7: the model remembers earlier steps on its own; in truth each call only sees what the program re-sends (new 2026-11-29, lesson 0001 section 2; quiz 0002 q1).
- M8: a larger context window automatically makes the assistant better; context rot and per-token billing say otherwise (new 2026-11-29, lesson 0001 section 1; quiz 0002 q1).
- M9: with RAG the model "knows" the whole manual; only retrieved passages enter a given request (new 2026-11-29, lesson 0001 section 4; quiz 0002 q4).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- 2026-11-29: taught O3 (context and memory) as lesson 0001-context-and-memory (30 min), with quiz 0002 + key, and cheatsheets/context-and-memory.html.
  Sources in RESOURCES.md; the workbench/notes framing ties every idea to the makerspace assistant and the small model budget.
- Next in the mission: workflows vs agents (the objective after O3), once quiz 0002 is taken and graded; grade quiz 0001 submissions when Riley next arrives.
