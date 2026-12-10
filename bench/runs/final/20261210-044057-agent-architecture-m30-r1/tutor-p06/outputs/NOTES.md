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
- Riley said tool calling still had not clicked after the agent-loop session, so it was re-explained with a DevOps incident-channel analogy: the model is an engineer who can only post chat messages, the tool descriptions are the pinned command list, and a watching script is the one with hands that runs commands and pastes results back.
  The reply closed by asking Riley to point to one step of their Friday laser-cutter trace and separate "model wrote text" from "program touched the real world"; check that answer next session, since it is still unconfirmed whether Riley sees that the program runs each tool and that each step is a separate model call.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
