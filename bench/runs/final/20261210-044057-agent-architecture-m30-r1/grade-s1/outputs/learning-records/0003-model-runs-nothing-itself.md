# The model running tools itself (M4) is the confirmed gap

Quiz 0001 showed Riley still has the model doing what the program does: opening the booking system on its own (q2) and running three tools inside one call (q4). This is M4, exactly the gap the quiz was built to probe. The loop itself is solid: q1, q3 and the first half of q5 were right, so context and memory can be taught on top of it.

**Evidence:** quiz 0001, submission s1, items q2, q4, q5 and q6; graded in `grades/0001-s1.json`.

**Implications:** q6 also showed M3, that the model remembers earlier sessions on its own. M4 and M3 share one boundary: a model call is text in, text out, the program runs every tool and re-feeds each result, and every call starts fresh. The context and memory lesson should open from that boundary rather than assuming it.
