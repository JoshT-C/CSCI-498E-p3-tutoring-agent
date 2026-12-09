# Agent architecture glossary

Terms for the makerspace assistant project: how the model, the program and the tools fit together.

## Terms

**model call**:
One invocation of the language model. It receives one input (the question, the tool descriptions, and every result so far) and produces one output: a tool request or the final answer.
In this workspace, a *step* is one turn of the loop: one model call plus the tool run it asks for.
_Avoid_: "run" for a model call; a run is the whole loop.