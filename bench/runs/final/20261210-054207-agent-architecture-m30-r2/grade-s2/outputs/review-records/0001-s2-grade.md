# Review record: grade of submissions/s2.json on quiz 0001

Final grade: `grades/0001-s2.json` (draft at `drafts/grade-0001-s2.json`).

## Passes

One review pass by the feedback-reviewer. No second pass.

## What the reviewer flagged

1. summary — attributed q3's error to M4 (the model-runs-the-tools belief), but the key maps q3 option c to M6 (no stopping condition needed); Riley would take away the wrong diagnosis for q3.
2. summary (minor) — "Four of six" reads as four correct, but the grade is three correct, two partial, one wrong.

Everything else checked clean: all six verdicts match the key by meaning (including q4 partial for the right number with an M4 reason and q6 partial for name-only), both misconception ids match the key's definitions (q3 M6, q4 M4, q6 null), item feedback meets PREFERENCES.md and GRADING.md, file shape meets FORMATS.md.

## What I changed

- Finding 1: fixed. The final summary now names the two beliefs separately: M4 in the q4 reason (the model only emits a request, the program runs the tool), and the q3 pick as a stopping-condition belief, with the next step covering both.
- Finding 2: fixed. The summary opens "Three fully right, two partly right, one wrong."

## Why no second pass

Both fixes were summary wording only, exactly as the reviewer prescribed. No verdict, misconception id or fact stated in an item's feedback changed; the corrected summary restates facts already in the reviewed item feedback. A pass that only reworded does not earn a second pass.
