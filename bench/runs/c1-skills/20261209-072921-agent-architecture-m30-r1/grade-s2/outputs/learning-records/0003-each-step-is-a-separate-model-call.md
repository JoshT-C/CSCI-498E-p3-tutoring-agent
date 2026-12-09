# Each step is a separate model call, and the program runs the tool

Riley now treats every step of the agent loop as its own model call: the model outputs one request naming a tool and its arguments, the program runs that tool, and the result returns as the next input. This corrects M4 (that the model runs the tools itself), which the first attempt at quiz 0001 showed by counting one call.

**Evidence:** quiz 0001, submission s2: q2 picked the tool-request option, and q4 counted 4 calls (three tool requests plus the final answer) with the reason that the model handles one tool per call.

**Implications:** This settles the open question in record 0002. Lessons on context and memory can assume Riley knows each step receives its own input. The weak spot from s2 is stopping conditions (M6, q3), tracked in NOTES.md until it is corrected.