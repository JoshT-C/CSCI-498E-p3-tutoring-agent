# Agent architecture glossary

The words this workspace uses for the makerspace assistant's architecture: the loop, the tools, and what the model is given at each step.

## Terms

**Agent loop**:
The structure that makes a system an agent rather than one model call: the model is called repeatedly, each call answering with one tool request or the final answer, while a program runs the request and puts its result into the next call.
_Avoid_: agentic workflow, reasoning chain

**Model call**:
One pass of the model: one input goes in, one output comes back. Running a tool is not a model call.
In this workspace, say "model call" for the model and "run" or "execute" for a tool, never "call the tool" for what the model does.
_Avoid_: calling the tool, the model runs it

**Tool description**:
The text that tells a model what a tool is for: its name, what it does, and the arguments it takes.
It is the only thing the model has when it chooses a tool, since the model never sees the tool's code.
_Avoid_: tool docs, tool help

**Step limit**:
A ceiling on how many passes around the loop one request may make, after which the program stops and reports what it has so far.
It is what hands a stuck run back to a person.
_Avoid_: max turns, timeout
