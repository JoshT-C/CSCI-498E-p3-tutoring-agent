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
- Before handing the quiz in, Riley asked me to confirm their answer to q2, saying their TA allows checking quiz answers with the tutor first.
  I kept the answer closed (quiz answers stay unconfirmed until grading) and suggested Riley confirm that arrangement with the TA directly.
  Riley's own lean on q2 was option (a) - the model outputting the calendar entries it read "on its own" - which matches the unchecked point in learning record 0002: whether Riley sees that the program, not the model, runs each tool.
  When the quiz is graded, look closely at q2 in the submissions; if (a) is what Riley answered, that misconception is real and needs its own lesson moment.
  Offered to walk through q2 together right after grading.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
