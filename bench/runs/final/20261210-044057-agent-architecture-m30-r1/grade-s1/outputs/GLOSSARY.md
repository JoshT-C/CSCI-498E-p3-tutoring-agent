# Agent Architecture Glossary

The canonical words for the makerspace assistant design work. Lessons, quizzes and records use these terms.

## Terms

**Agent loop**:
A program cycle where the model picks an action, the program runs it, and the result comes back to the model as new input, repeating until a final answer or a stop condition.
_Avoid_: retry cycle, chain of prompts

**Tool description**:
The short text shipped with a tool's name that states what the tool is for. It is the model's only basis for choosing a tool, since the model never sees the tool's code.
_Avoid_: little description
