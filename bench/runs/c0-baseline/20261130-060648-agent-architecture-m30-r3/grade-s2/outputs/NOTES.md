# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Four days later, from memory, Riley still had the loop solid: what makes a system an agent, that the model's tool-call output is a request naming the tool and arguments, and that the result returns as the model's next input for a fresh call (learning record 0003).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Does not yet know that the model picks a tool from the description the program gives it, not from the tool's name (quiz 0001 s2, q6); M6, that an agent needs no stopping condition, showed in q3.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s2 is graded in `grades/0001-s2.json`: q1, q2 and q5 correct; q4 partial, the count right but the reasoning showed M4; q3 wrong, M6; q6 partial, name-only tool choice.
  s1 is still ungraded; grade it only if Riley asks, since s2 already shows where they are.
- Open threads from s2: keep "the model asks, the program runs" in front of Riley (M4, learning record 0004); correct M6 once with a cost example; Riley was asked to write a two-sentence tool description plus parameters for a tool of their design (say `check_booking`) and bring it to the next session to check whether the model could pick it.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
