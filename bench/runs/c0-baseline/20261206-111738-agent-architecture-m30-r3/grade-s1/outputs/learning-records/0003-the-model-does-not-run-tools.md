# The model requests tools; the program runs them

On quiz 0001 (submission s1) Riley answered as if the model acts on the world by itself: picking the option where the model "read the booking system on its own" (q2) and counting one model call because the model "runs the 3 tools itself" (q4) - misconception M4, the exact gap record 0002 flagged as not yet checked. The loop itself is solid (q1 and q3 correct) and Riley knows the model picks tools from their descriptions (q6 first half), so the division of labour - every step is a separate model call, and the program executes each tool and feeds the result back - is the specific thing to teach next.

**Evidence:** quiz 0001, submission s1, items q2 and q4; graded in grades/0001-s1.json.

**Implications:** Before or alongside the context-and-memory lesson, make the model/program split explicit: the model outputs text (a tool request), the program runs the action and calls the model again with the result. Riley's added claim in q6 - that the model "remembers on its own" which tool it picked in earlier sessions (M3-family) - should be corrected directly in the memory lesson.