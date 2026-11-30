# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Retained the loop, the model's tool-request output, and the feedback step from memory four days later (quiz 0001 s2, graded; learning record 0003).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Still believes the model runs the tools itself (M4) - it showed in the reasoning behind a correct q4 count - and that an agent left long enough eventually succeeds, with no stopping condition needed (M6, quiz 0001 s2 q3). Also thinks the model picks tools by name alone, not by their descriptions (s2 q6).
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s2 is graded in `grades/0001-s2.json` (4 of 6 full credit: q1, q2, q5 correct; q4 partial on M4 reasoning; q3 wrong, M6; q6 partial on tool descriptions). s1 is still ungraded; grading it would show how much was spacing versus initial understanding.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
