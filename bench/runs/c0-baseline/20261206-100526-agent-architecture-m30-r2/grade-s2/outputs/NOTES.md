# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- The loop still after a gap: what makes a system an agent, that a tool request is the model's output, and that the result goes back into the model's next input; counts each step as a separate model call (learning record 0003, quiz 0001 s2).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Stopping conditions faded: picked "let the loop run longer" on quiz 0001 s2 (M6) after picking the step limit on s1.
- Still explains the model as "running" the tools itself (M4 residue, s2 q4) even though s2 q2's option is right; and picks tools by name rather than by their full description (s2 q6).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `s2` graded 2026-12-06 (`grades/0001-s2.json`): q1, q2, q5 correct; q3 wrong (M6); q4 partial (right count, M4 in the reason); q6 partial (name only).
  `s1` still ungraded. Its pattern mirrors s2: knew the tool descriptions (q6) but added a wrong claim that the model remembers its tool choices across sessions on its own — revisit that claim when memory is taught.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
