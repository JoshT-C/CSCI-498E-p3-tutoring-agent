# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- The structure of an agent, confirmed: an agent is defined by the loop, not by prompt size or model size, and a looping agent needs a stopping condition (quiz 0001, s1, q1 and q3).
- The model picks a tool from the tool's name and description (quiz 0001, s1, q6, first half).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Believes the model does the work itself (M4, open): said the model "read by opening the booking system on its own" (q2) and counted 1 model call for a three-tool run (q4). The model only outputs a request; the program runs each tool, and every step is a separate model call (learning record 0003).
- Believes the model remembers earlier sessions on its own (q6, M3). Memory is not automatic: the program has to build it and feed it back into the input.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `s1` is graded (`grades/0001-s1.json`): 2 correct (q1, q3), 2 partial (q5, q6), 2 wrong (q2, q4). `s2` is still ungraded; grading it will show whether the spacing faded M4.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
  The q6 answer suggests that lesson should open by undoing "the model remembers on its own", and should also make "who does what" explicit (M4) before stacking memory on the loop.