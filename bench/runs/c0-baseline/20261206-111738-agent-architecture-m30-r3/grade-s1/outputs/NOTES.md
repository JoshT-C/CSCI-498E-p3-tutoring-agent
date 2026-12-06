# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- An agent needs a stopping condition: answered quiz 0001 s1 q3 correctly (step limit against a looping coding agent) and tied the loop's shape to what makes a system an agent (q1).
- The model picks a tool from its description - name and what it does - from quiz 0001 s1 q6's first half.

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Believes the model itself runs the tools (misconception M4): on quiz 0001 s1 picked the option where the model opens the booking system on its own (q2) and counted one model call because the model "runs the 3 tools itself" (q4). The division of labour - the model outputs a request, the program executes and calls the model again - is the gap (learning record 0003).
- Said the model "remembers on its own" which tool it picked in earlier sessions (quiz 0001 s1 q6) - an automatic-memory misconception (M3-family); the context-and-memory lesson should correct it head-on.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
- s1 is graded: `grades/0001-s1.json` - 2 correct (q1, q3), 2 partial (q5 missing the "why", q6 right about descriptions but with a false memory claim), 2 wrong (q2, q4, both M4). s2 is still ungraded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits; q6's "remembers on its own" claim shows why that lesson matters to Riley.