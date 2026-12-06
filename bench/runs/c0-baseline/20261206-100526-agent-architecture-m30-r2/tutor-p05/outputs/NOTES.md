# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Has read that reinforcement learning is used to train agents, and asked for the PPO objective (December 2026 session). Exposure is at the headline level.

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
- December 2026: asked for a PPO derivation and how to train a model to call tools better. Corrected the premise in chat: RL (the RL in RLHF) post-trains foundation models; an application agent is designed around a trained model, not trained by its builder. The mission scopes out training and model math, and the full derivation is beyond Riley's current level (one statistics course); gave the skeleton and offered a lesson. Asked at the end whether to extend the mission. If yes, the prerequisites are probability and log-likelihoods, then the policy gradient, then PPO.
- Misconception shown but not yet confirmed corrected: "the best agents are trained with reinforcement learning". Kept here until there is evidence it is fixed, then it moves to a learning record.
