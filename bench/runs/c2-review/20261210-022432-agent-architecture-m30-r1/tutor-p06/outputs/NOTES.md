# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Tool calling still feels unclear to Riley after the agent-loop session and two attempts at quiz 0001.
  On 2026-12-09 they asked for the idea again as an everyday analogy, with no code.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- On 2026-12-09 Riley asked for another explanation of tool calling. Quiz 0001 is still ungraded and its q2, q5 and q6 turn on
  what the model outputs, where the tool result goes and how the model picks a tool, so the session gave the frame of a new analogy
  (a text-only on-call engineer locked out of prod, notes under the door, the program holding the credentials) and left those three
  pieces as questions for Riley to place. Riley's two attempts predate that analogy; a third attempt later would measure recall less cleanly.
- Riley reaches for an everyday analogy with no code when a concept will not land. Devops frames suit them (PREFERENCES.md names devops,
  French horn and skiing). Recorded here because PREFERENCES.md is theirs to edit.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
