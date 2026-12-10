# Review loop for grades/0001-s2.json

- Passes run: 1 (the reviewer ran once; a second pass was not earned, because the revisions reworded feedback only and changed no verdict, no misconception id, and no fact stated in the feedback).
- The `grader` subagent graded `submissions/s2.json` against `keys/0001.json` and wrote the draft to `drafts/grade-0001-s2.json`.
- Verdicts as drafted and confirmed by the reviewer: q1 wrong (M2), q2 wrong (M5), q3 wrong (null), q4 wrong (M6), q5 partial (M1), q6 partial (null).

## What the reviewer flagged

- F1 (q5): the next step was a general explaining habit with no place or occasion to act on it, which this learner rejects.
- F2 (summary): it called q4 and q6 "the two listening experiments", but only q4 holds a listening comparison; q6's action is a say-it-out-loud drill.

## What was changed

- F1 fixed: q5's last sentence now tells the learner to rewrite the answer before the next practice, naming the endurance cost in the second sentence.
- F2 fixed: the summary now says "the two drills you wrote for yourself at the end of q4 and q6" and names each drill plainly.

## Notes

- Nothing declined: both findings were wording fixes and both were applied.
- The grader reported that the key's distractor maps use M4, M5 and M6, which are defined only in the key, while NOTES.md carried only M1-M3. Per GRADING.md, ids used by the keys count as workspace ids, so the verdicts name M5 and M6; their feedback describes the beliefs in plain words, and NOTES.md was updated to define them.
