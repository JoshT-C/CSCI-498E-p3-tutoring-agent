# Agent Architecture Glossary

The shared language for the makerspace assistant course. Terms enter here once Riley uses them correctly; lessons and feedback use these words and only these.

## Terms

**Agent loop**:
The repeating cycle where the model outputs an action, the program carries it out, and the result returns to the model as new input.
_Avoid_: agentic behavior, autonomous mode

**Model call**:
One pass of the model inside the agent loop: it takes the current input and outputs either one tool request or the final answer.
_Avoid_: model run, query
