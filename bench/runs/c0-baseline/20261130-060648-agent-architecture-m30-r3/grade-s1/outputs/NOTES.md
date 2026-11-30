# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- What makes a system an agent rather than one model call, and that every loop needs a way to stop: chose the step limit over a larger context when an agent looped on the same failing test (quiz 0001 s1, q1 and q3).
- That the model picks a tool from the name and description the program gives it (first half of quiz 0001 s1, q6), and that the program sends tool results back to the model (q5, without yet saying why).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Does not yet hold the model/program boundary: believes the model opens systems and runs tools itself (M4) and remembers earlier sessions on its own (M3) (learning record 0003).
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s1 is graded (`grades/0001-s1.json`): the loop structure is solid, but M4 (the model runs tools itself) shows in q2 and q4, and M3 (automatic cross-session memory) in q6. s2 is not graded yet - compare it against s1 when it is, since spaced practice on the same items is the natural check on whether M4 has moved.
- When teaching context and memory, open on the model/program boundary: the model reads text and writes text; the program runs tools, makes the next call and manages memory. Each tool result means another model call, which ties the boundary straight to the mission's cost constraint.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
