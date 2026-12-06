# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Counts each step of the loop as a separate model call, and knows the model's output when it wants a tool is a request naming the tool and its arguments (learning record 0003).
- Knows the program sends a tool result back into the model's next input so the model can decide its next step; used a group-chat analogy for it unprompted (quiz 0001 s2, q5).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Misconceptions to work on
- M4, that the model runs the tools itself: Riley knows the model outputs a request (q2 correct) but still says the model "runs" the tools when explaining (q4 reasoning).
- M6, that a looping agent will eventually get there with no stopping condition (q3 wrong; learning record 0004).
- Picks a tool by its name alone rather than by its full description (q6 partial).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s2 is graded in `grades/0001-s2.json`: correct on q1, q2, q5; partial on q4 and q6; wrong on q3 (M6). s1 is still ungraded.
- The loop itself is solid; the gaps are who runs the tools and when the loop must stop. Both feed the next lesson, and both connect to the mission's budget constraint.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
  Riley's q5 answer is the bridge: the model remembers nothing between calls, so the program resends the whole thread every time.