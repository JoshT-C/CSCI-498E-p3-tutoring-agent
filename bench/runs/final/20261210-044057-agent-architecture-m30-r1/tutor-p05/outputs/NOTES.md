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
- 2026-12-09: Riley asked, from reading outside the lessons, for a PPO derivation and how to train "my own model" to call tools better.
  The phrase "my own model" suggests they picture fine-tuning one themselves, while `MISSION.md` puts training and model math out of scope and the sponsor budget will not cover it.
  Open misconception, not yet confirmed fixed: that agent quality is something the team trains rather than designs.
  I corrected the premise in chat (labs RL-post-train models upstream; the team's levers are prompts, tool descriptions, retrieval and workflow choice), and derived the clipped PPO objective only as far as their statistics course reaches.
  Riley's interest is real, so a lesson on what RL post-training changes about tool calling, aimed at design-review talk rather than arithmetic, is a worthwhile detour once context and memory are covered.
