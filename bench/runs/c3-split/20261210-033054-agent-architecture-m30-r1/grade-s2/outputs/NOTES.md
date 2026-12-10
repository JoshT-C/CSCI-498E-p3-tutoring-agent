# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- When the model calls a tool, it outputs a request naming the tool and its arguments, and the tool's result comes back as the model's next input; both were right on the s2 retake of quiz 0001 (learning record 0003).
- How to count model calls in a run: one per tool request plus one for the final answer (quiz 0001 s2, q4).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Not yet firm: that the program, not the model, runs each tool (M4 still shows in reasoning, quiz 0001 s2 q4), that a loop needs a stopping condition (M6, s2 q3), and that the model picks tools from their descriptions, not names alone (s2 q6).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s2 is graded in `grades/0001-s2.json`; s1 is not graded yet.
  s2 held the loop items (q1, q2, q5 correct; q2 was wrong on s1), q4 got the count but reasoned with the model running the tools, q3 flipped from right on s1 to wrong on s2, and q6 chose tools by name only.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
  Teach it with the model-versus-program split explicit, and treat model calls and per-turn cost as quantities, since Riley's own loop sketch still needs a stop condition.
