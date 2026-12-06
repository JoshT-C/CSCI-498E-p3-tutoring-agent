# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Holds the loop's mechanics from memory (quiz 0001, s2): the model outputs a request when it wants a tool, the result comes back as the model's next input, and each step is a separate model call (learning record 0003).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Still explains a run as if the model runs the tools itself (M4), even while picking the right option, and thinks a stuck agent may get there eventually (M6) — both shown in quiz 0001 s2; M6 was answered correctly on the day of the session, so it is fragile.
- Picks tools by name alone from memory; description-based selection (name, purpose, parameters) was right on the day of the session but faded.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s2 is graded in `grades/0001-s2.json`; s1 is still ungraded.
- Next step before or alongside the mission's next big topic, context and memory: have Riley trace one request through the loop, naming who acts at each step (model requests, program runs) and what stops the loop (learning record 0003).
- Context and memory is next in the mission, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
