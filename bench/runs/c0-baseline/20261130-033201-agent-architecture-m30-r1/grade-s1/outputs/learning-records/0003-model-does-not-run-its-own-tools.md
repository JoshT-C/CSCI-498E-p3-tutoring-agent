# Riley believes the model runs its own tools (M4)

Quiz 0001, submission s1, confirms the misconception that was flagged as unchecked in learning record 0002: Riley thinks the model itself carries out tools in a single call. They chose "the model read the calendar by opening the booking system" for q2, answered 1 model call for a three-tool run on q4 with the stated reason "it runs the 3 tools itself", and added on q6 that the model "remembers on its own" tool choices from earlier sessions (M3).
Every lesson that touches cost, context or memory must first restate the split: the model outputs text (a tool request), the program runs the tool and calls the model again with the result.

**Evidence:** quiz 0001, submission s1, items q2, q4 and q6; verdicts in `grades/0001-s1.json`.
**Implications:** do not teach token or context cost yet: Riley's mental model of the loop has the model doing the program's job, so call counts and token costs do not add up in their head. Re-check with s2 (spaced, taken four days later) before deciding how much re-teaching M4 needs.
