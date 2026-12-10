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
- Had not met policy gradients, PPO, or reward design before 2026-12-10; covered in chat, not yet checked.

## Misconceptions on record
- M1: that an agent's tool calling gets better mainly by training a model with reinforcement learning.
  Riley raised this on 2026-12-10 after reading that "the best agents are trained with RL".
  Partly true of the frontier model behind an agent, not a lever a building team pulls; their leverage is the prompt, the tool descriptions, the context and the loop.
  Corrected in chat; not yet confirmed by Riley, so keep testing it.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
- On 2026-12-10 Riley asked for a PPO derivation and how to train their own model for tool calling.
  `MISSION.md` puts training and the math inside models out of scope, and the design review is in five weeks, so this is a side interest rather than a mission step.
  I gave a compact derivation in chat and offered a lesson; the mission path (context and memory) stays the default next thing to teach.
  Ask Riley before re-scoping the mission's out-of-scope list if this interest holds.
