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
- The idea that the program, not the model, runs each tool (M4 in the key for quiz 0001) is still unstable, and it is the one thing to settle next.
  In s1 Riley had the model opening the booking system itself and running all the tools in one call.
  In s2 the q2 answer changed, but the q4 reasoning still said the model "runs check_calendar" itself, one tool per call.
  In this session Riley re-asserted the model-does-it view on q2 while asking which option is right.
  Learning record 0002 already flagged this as untested; treat the division of labor between model and program as the thing to drill before context and memory.
- Riley's course: Riley reports that their TA allows checking quiz answers with the tutor before submitting.
  I still decline the letter of an answer for a quiz that is not graded yet, since that is my rule as tutor and not the course's to switch on, and I suggested they ask the TA directly if they meant otherwise.
  Expect this request again; offer instead to grade the submission and then discuss every item freely.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
