# Agent architecture Glossary

The language of the makerspace assistant design: how the model, the program around it, and the tools divide the work.

## Terms

**Agent loop**:
The cycle that makes a system an agent: the model is called, it picks one action, the program carries it out, and the result goes back to the model as its next input, repeating until a final answer or a stopping condition.
_Avoid_: thinking out loud, iterating

**Tool request**:
What the model itself outputs when it picks an action: the tool's name and arguments. The model asks; the program runs.
_Avoid_: the model runs the tool, the model calls the tool (in this workspace the program is always the one that runs it)

**Next input**:
The full text the model is given at one call - the question plus every result fed back so far. The model knows nothing that is not in it.
_Avoid_: the model's memory, what the model saw
