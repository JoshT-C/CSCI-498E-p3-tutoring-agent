# Open misconception M4: Riley thinks the model runs its own tools

Grading quiz 0001, submission s1 shows Riley believes the model itself opens the booking system to read calendar entries (q2) and counts one model call because the model "runs the 3 tools itself and answers" (q4). Learning record 0002 flagged this as not yet checked; it is now a misconception to work on: the model only outputs a request naming a tool and arguments, the program runs the tool, and each result comes back as a fresh model call.

**Evidence:** quiz 0001, submission s1, items q2 and q4; the same belief appears in q6's aside about the model remembering earlier sessions on its own (M3).

**Implications:** Fix M4 before starting context and memory, because "what the model sees at each call" depends on the model-program boundary. A paper retracing of one request, marking who performs each step and counting model calls, is the practice to close it.
