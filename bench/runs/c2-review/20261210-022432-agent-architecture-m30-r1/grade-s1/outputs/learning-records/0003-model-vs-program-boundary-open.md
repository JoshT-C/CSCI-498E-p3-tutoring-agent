# The model-versus-program boundary is the open gap (M4, M3)

Quiz 0001 submission s1 shows Riley holds the loop's structure (what makes an agent, why a stuck loop needs a step limit) but still hands the model powers it does not have: opening the booking system itself (q2), running three tools inside one call (q4, misconception M4), and remembering tool choices from earlier sessions on its own (q6, misconception M3).
Neither misconception is corrected yet, so lessons on context and memory must keep drawing the line explicitly: the model only writes text, and the program runs every tool, stores everything, and calls the model again with each result.

**Evidence:** Quiz 0001, submission s1: q1 and q3 correct; q2 and q4 wrong with M4; q6 partial with M3 in the added claim; q5 partial, missing the "why" half.

**Implications:** This gap sits directly under the next topics. "What the model sees at each step" and "what the assistant saves between sessions" are both invisible to a learner who thinks the model itself acts and remembers. Fix it with a two-column trace (model outputs / program does) before teaching retrieval or memory.
