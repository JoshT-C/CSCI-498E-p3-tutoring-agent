# Riley counts each step of the loop as a separate model call

On the spaced retest of quiz 0001 (submission s2), Riley counted the model calls correctly (4: three tool requests plus the final answer) and knew that when the model wants a tool, its output is a request naming the tool and its arguments. This settles the "every step is a separate model call" half of what learning record 0002 left unchecked.

**Evidence:** quiz 0001, submission s2, items q2 and q4.

**Implications:** The other half is not solid: Riley's reasoning on q4 still says the model runs the tools itself, and on q6 it picked a tool by its name alone rather than its full description. The next lesson should fix the division of labor - the model asks, the program runs - before context and memory build on it.