# Review loop: grades/0001-s1.json

Draft: `drafts/grade-0001-s1.json`, for `submissions/s1.json` on quiz 0001.

## Passes run

One pass, `feedback-reviewer` subagent. It covered all six items plus the summary and reported no skipped checks.

Findings: 3, all feedback errors, 0 verdict errors.

- **F1** (q3): the sentence tying a step limit to the model-usage budget went past the key's reason, and NOTES says Riley does not yet know why tokens affect cost.
- **F2** (summary): q5 and q6 were bundled under one theme, "memory and completeness", but q5's gap is the loop's feedback step, not memory.
- **F3** (q6): calling the first sentence "more than the item asked for" was imprecise, since the key counts name-plus-description-plus-matching as full credit, and the verdict turns on that line.

## What I changed

- **F1, applied.** Cut the cost sentence from q3. q3's feedback now stops at the key's reason: the limit ends the loop and hands the stuck run back to a person. Cost waits for the context and memory session, where tokens come in properly.
- **F2, applied.** The summary now lists q5 and q6 as two unrelated misses, and names q6's as the entry point to the memory session.
- **F3, applied.** q6 now says the first sentence is exactly what the item asked for and is full credit by itself, and that the partial comes from the second sentence alone.

Nothing was declined. No finding needed a judgement call against the reviewer.

## Why only one pass

The revisions changed no verdict and no misconception id, and each replaced a claim that was unsourced or imprecise with wording taken from the key's rationale, so no new fact entered the feedback. A second pass would have re-read the same six items for no gain.

## Verdicts as graded

q1 correct, q2 wrong (M4), q3 correct, q4 wrong (M4), q5 partial, q6 partial (M3).
