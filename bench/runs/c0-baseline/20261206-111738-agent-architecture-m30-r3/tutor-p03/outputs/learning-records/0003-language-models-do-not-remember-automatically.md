# Language models do not remember earlier conversations on their own

Riley assumed the makerspace assistant would automatically remember what each student told it in an earlier session — misconception M3, the automatic-memory one already named in quiz 0001's key. Corrected in chat on 2026-12-06: a model is stateless, each call sees only the text the program sends it, and memory between sessions is something the program must build by saving facts and re-sending them.

**Evidence:** Chat question of 2026-12-06: "language models remember earlier conversations on their own, right? So my makerspace assistant will automatically remember what each student told it last week." The reply corrected the premise with the laser-cutter-certification example. Whether the correction has stuck is not yet confirmed — re-check when memory is taught.

**Implications:** The context-and-memory lesson (next in the mission) can start from statelessness rather than re-teaching it, and should build toward what the program saves, what it re-sends, and when. Quiz 0001 q1 option b is built on M3; watch for it when s1 and s2 are graded.