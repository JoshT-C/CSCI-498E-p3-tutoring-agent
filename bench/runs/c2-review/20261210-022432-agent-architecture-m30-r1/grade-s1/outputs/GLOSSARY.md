# Agent architecture Glossary

The canonical language for the makerspace assistant work. Terms enter only once Riley uses them correctly.

## Terms

**Agent loop**:
A program that calls the model repeatedly, where each model output either requests one tool or gives the final answer, and the program runs every tool and returns each result as the model's next input.
_Avoid_: autonomous AI, "the model figures it out"

**Tool description**:
The name, what-it-does text and parameters the program gives the model for each tool; the model picks which tool to request by matching the request to these descriptions.
_Avoid_: tool list, tool docs
