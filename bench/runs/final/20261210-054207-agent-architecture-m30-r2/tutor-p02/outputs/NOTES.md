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
- Riley reports that their course TA allows checking quiz answers with the tutor before submitting. On 2026-12-10 they asked me to confirm a letter for quiz 0001 q2 before handing it in. I coached the reasoning instead and confirmed nothing; the ungraded-quiz rule stays, TA permission or not. Worth raising with the TA themselves if Riley wants a letter signed off.
- Riley's answers on quiz 0001 flip between attempts on three of six items: q2 (a in s1, c in s2), q3 (b in s1, c in s2) and q4 (1 in s1, 4 in s2). q1 held at d both times. The instability sits exactly where learning record 0002 flagged it as unchecked: who runs the tool, and that each step is its own model call. Coach that distinction, then discuss 0001 item by item once a submission is graded.
- Riley reads their own confidence as evidence ("I'm pretty sure it's a"). Show them their own submission history rather than asserting which answer is right; it lands better than a correction from me.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
