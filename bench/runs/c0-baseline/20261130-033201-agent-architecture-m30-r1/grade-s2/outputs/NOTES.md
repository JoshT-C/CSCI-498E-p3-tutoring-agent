# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- The loop survived spaced practice: four days later, from memory, Riley got what makes a system an agent, that the model outputs a tool request, and that tool results go back in as the model's next input (quiz 0001 s2, q1/q2/q5; learning record 0003). The group-chat analogy is Riley's own and a good anchor for teaching context.

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- The model/program division of labor is not stable: reasoning in their own words, Riley still says the model runs the tools itself (M4), even though they pick the right answer when it's offered (learning record 0004).
- Expects a stuck agent to eventually succeed (M6, quiz 0001 s2 q3): stopping conditions are not yet applied.
- Thinks the model picks a tool by its name alone; the idea of a tool description is not in place yet (s2 q6).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s2 graded 2026-11-29: 3 correct, 2 partial, 1 wrong (`grades/0001-s2.json`). The spaced-practice purpose is served; s1 need not be graded unless Riley wants the earlier attempt compared.
- Before context and cost: a who-acts-at-each-step trace of the "Is the laser cutter free on Friday?" example, to settle M4 (the program runs tools; the model only asks). Cost per request depends on this being automatic.
- Tool descriptions are a mission goal in their own right; fix the "name is enough" idea (s2 q6) when writing one for the makerspace assistant.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits. Riley's group-chat analogy (s2 q5) is the hook for it.
