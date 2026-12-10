# Agent architecture Glossary

The working language for the makerspace assistant course: the loop, its tools, and the boundary between the model and the program around it.

## Terms

**Agent loop**:
A model called over and over, where each call returns either one tool request or the final answer, and the program runs the requested tool and feeds its result back to the model.
_Avoid_: autonomous mode, the AI doing its thing

**Tool description**:
A tool's name plus a short statement of what it does, handed to the model as input; it is all the model has for choosing which tool to call.
_Avoid_: tool docs, function signature
