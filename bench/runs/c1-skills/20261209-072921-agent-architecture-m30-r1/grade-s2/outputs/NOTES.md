# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Each step is a separate model call, and the program, not the model, runs each tool: on quiz 0001 s2 they picked the tool-request option (q2) and counted 4 calls (q4), correcting s1's "the model runs the 3 tools in one call" (M4 corrected; learning record 0003).
- The full path of a tool result: it goes back in as part of the model's next input, so the model can pick its next step (quiz 0001 s2, q5).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Stopping conditions: picked "left to run longer, it will eventually fix the bug" (M6) on quiz 0001 s2 q3, after picking the step limit on s1. Unstable; revisit before the context lesson.
- Tool selection: says the model picks by the tool's name alone (s2 q6, graded partial); has not yet said the description and parameters are what it matches on.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s2 is graded in `grades/0001-s2.json`: 4 correct, q6 partial (name only), q3 wrong (M6). s1 is still ungraded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits. Revisit stopping conditions first or alongside it, since M6 showed on s2 q3.
