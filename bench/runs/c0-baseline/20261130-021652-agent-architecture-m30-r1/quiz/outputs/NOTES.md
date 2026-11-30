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
- Quiz 0002 (O4, workflows vs agents) was written 2026-11-29 ahead of any lesson on O4: it is a check of the objective itself, grounded in the Anthropic "Building Effective Agents" article (see `RESOURCES.md`).
  Riley has not been taught the workflow side yet, so expect rough answers on the items about when a workflow is the better choice; a lesson on O4 is the natural next step after grading it.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.

## Misconception ids in use
- M1: a longer, more detailed prompt is what makes a system an agent (key 0001 q1).
- M3: an agent automatically remembers every earlier conversation (key 0001 q1).
- M4: the model runs the tools itself, rather than the program around it (key 0001 q2, q4).
- M6: an agent needs no stopping condition; given enough time it will get there (key 0001 q3).
- M7: several model calls in one request is what makes a system an agent (key 0002 q1, q3).
- M8: calling tools or branching on model output requires an agent; a workflow cannot (key 0002 q1, q2, q4).
- M9: an agent is the better choice by default; more autonomy is worth its cost without evidence (key 0002 q2, q4, q6).
