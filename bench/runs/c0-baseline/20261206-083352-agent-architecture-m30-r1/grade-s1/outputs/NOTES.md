# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- What makes a system an agent — the loop, not a longer prompt or a bigger model — and why a looping agent needs a stopping condition such as a step limit (quiz 0001, items q1 and q3).
- That tool results go back to the model, though not yet why that matters: stated the what, missed the why (quiz 0001 q5, partial).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Does not yet see that the model never runs a tool itself: thinks the model opens the booking system (quiz 0001 q2) and counts a multi-tool run as one model call (q4) — misconception M4, confirmed by submission s1 (learning record 0003).
- Believes the assistant remembers earlier sessions on its own (q6) — misconception M3; memory between visits has to be built by the program saving and re-sending.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
- s1 graded 2026-12-06 → `grades/0001-s1.json`: 2 correct (q1, q3), 2 partial (q5, q6), 2 wrong (q2, q4). Live misconceptions: M4 (the model runs the tools itself; a whole run is one call) and M3 (the model remembers earlier sessions on its own). s2 is still ungraded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
- Before that lesson, reinforce "the program runs the tools; every step is its own model call" — e.g. trace a request on paper, marking every model call and every program action (learning record 0003).
