# Agent architecture Glossary

The language this workspace uses for the makerspace assistant's architecture. A term appears here only once Riley can use it correctly, so it also tracks what is settled.

## Terms

**Agent**:
A model called in a loop, where the model picks an action, the program carries it out, and the result comes back to the model, until the task is done or a limit stops it.
_Avoid_: Chatbot, assistant, autonomous AI

**Model call**:
One pass of text in and text out from the model. Each tool request is its own model call, and so is the final answer.
_Avoid_: A turn, a prompt, "asking it again"
