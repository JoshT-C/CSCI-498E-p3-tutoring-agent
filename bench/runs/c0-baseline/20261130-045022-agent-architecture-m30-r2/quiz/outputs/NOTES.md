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
- Quiz 0002 (workflows vs agents, objective O4) was written on 2026-11-29 from Anthropic's "Building effective agents" (see `RESOURCES.md`).
  O4 has no lesson yet: the quiz is deliberately ahead of the lessons, and Riley has not seen the workflow/agent distinction taught. A lesson on O4 is the natural next teach request after Riley takes it.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.

## Misconception ids in use
- M1: a longer, more detailed prompt is what makes a system an agent (key 0001, q1).
- M3: an agent automatically remembers every earlier conversation (key 0001, q1).
- M4: the model itself carries out the tools (key 0001, q2 and q4; key 0002, q1).
- M6: an agent needs no stopping condition (key 0001, q3).
- M7: whether a system uses a model at all, rather than who owns the control flow, decides if it is an agent - so a workflow has "no real AI" and any system calling a model is an agent (key 0002, q1-q3).
- M8: more flexibility is always the better choice, so an agent beats a workflow everywhere (key 0002, q4).
- M9: a system is an agent because the code fixes and drives the steps, reversing the distinction (key 0002, q1).
- M2 and M5 are not assigned yet; take the next free id when a new misconception appears.
