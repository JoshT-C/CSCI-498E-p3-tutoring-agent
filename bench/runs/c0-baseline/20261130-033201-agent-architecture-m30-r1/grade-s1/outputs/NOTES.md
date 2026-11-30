# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- From quiz 0001 s1 (graded in `grades/0001-s1.json`): what makes a system an agent is the loop, not a long prompt or big context (q1); a step limit is the safeguard against a looping agent (q3); and the model picks tools from the names and descriptions it is given (q6, first half).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Holds M4, that the model runs its own tools inside one call (quiz 0001 s1, q2 and q4), and M3, that the model remembers earlier sessions on its own (s1, q6). See learning record 0003; correct both before teaching tokens and cost.
- On q5 (s1) they said the tool result goes back to the model but not that the program calls the model again with it; the second call is not yet solid.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s1 is graded (`grades/0001-s1.json`, 2 correct, 2 partial, 2 wrong); s2 is still ungraded. Grade s2 next: it shows whether M4 survived four days of spacing, and that verdict decides how much of the tool-calling split needs re-teaching before context and memory.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
