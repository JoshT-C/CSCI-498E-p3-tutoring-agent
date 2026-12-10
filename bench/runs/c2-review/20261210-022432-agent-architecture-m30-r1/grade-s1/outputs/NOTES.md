# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Confirmed by quiz 0001 s1: what makes a system an agent (q1), and that a stuck loop needs a step limit (q3).
- The model picks a tool by matching the request to the tool descriptions it is given (q6, first half).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Does not yet hold the model-versus-program line: believes the model runs tools and reads systems itself (M4), and that it remembers earlier sessions on its own (M3). Open as of quiz 0001 s1, see learning record 0003.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s1 is graded (`grades/0001-s1.json`, 2026-12-09): q1 and q3 correct, q5 and q6 partial, q2 and q4 wrong. The grade reveals the key answers, so grading s2 next should focus on what changed between the attempts.
- First move in the next session: correct M4 with a two-column trace (what the model outputs / what the program does) before starting context and memory.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
