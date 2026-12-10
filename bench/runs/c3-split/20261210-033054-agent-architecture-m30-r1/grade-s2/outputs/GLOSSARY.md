# Agent architecture Glossary

The working vocabulary for the makerspace assistant design, starting from the loop and growing outward.

## Terms

**Agent loop**:
The repeating cycle where the model chooses an action, the program carries it out, and the result returns to the model as its next input, until a final answer or a stopping condition.
_Avoid_: chain of calls, "the model runs the tools in a loop"

**Model call**:
One pass where the program gives the model its current input and the model returns one output: either a single tool request or the final answer.
