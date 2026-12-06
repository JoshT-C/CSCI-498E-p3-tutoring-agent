# The model does not remember earlier conversations on its own

Riley believed a language model automatically remembers earlier conversations, and concluded the makerspace assistant would automatically remember what each student told it last week. Corrected in chat on 2026-12-06: every model call sees only the text given to it, and remembering between sessions is the program's job — save the fact somewhere, then put it back into later inputs. The same belief had appeared in quiz 0001 submission s1 (item q6), so it is a settled pattern, not a one-off slip.

**Evidence:** Stated the belief in a chat request ("language models remember earlier conversations on their own, right?") and in s1's q6 response. The correction was delivered with a follow-up question; whether it landed is still to be confirmed.

**Implications:** Memory is the next step in the mission (context and memory). If the follow-up confirms the correction, build the context-and-memory lesson next; if not, revisit it with a different example. This also reinforces the floor from record 0001: the model knows only its training plus the text it is given.