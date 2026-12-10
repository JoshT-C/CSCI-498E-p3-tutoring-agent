# 0001 - Lesson review: the 30-minute horn warm-up

Draft: `drafts/0001-thirty-minute-horn-warm-up.html`. Placed: `lessons/0001-thirty-minute-horn-warm-up.html` (diff-checked identical to the reviewed draft).

## Subagent notes

- First `lesson-writer` run read all inputs and ended without writing the draft file; it could not be resumed (no transcript). A fresh `lesson-writer` run produced the draft. Verified on disk before reviewing.

## Step 5 check: findings and fixes (all applied to the draft before placing)

1. "Hard pressing with a pressurized exhale may cause injury" overstated the Embouchure article, which lists intraocular/intracranial pressure and heart-rate/blood-pressure changes, not injury. Rewritten precisely in all three places (pressure section, stop-signs section, scenario feedback).
2. "Very soft practice is the embouchure's route back" generalized a narrow source claim (soft practice helping a pucker setting keep its aperture closed). Rewritten in both places: the citation now states what the article reports, and the soft-block reasoning is presented as this routine's own.
3. "Long notes and articulation study go back to Arban's 1864 method" is not in the Arban article (it says only that the method is still studied). Rewritten in the blocks section and Go further; content claims about the method book removed.
4. Interval error: "a third on to the F above middle C" from middle C is a fourth. Fixed, and "the C above it" clarified to "middle C".
5. Worked example had three stop checks (minute 15-18 "nothing moved" plus a separate minute-18 check) against the timeline's two. Merged the two steps into one check that fires at 15-18; the 21-24 second check and the 14-played/14-rested log arithmetic are unchanged and still close.
6. Figure 1's line "less stamina for what is left" reached the box border; shortened to "less stamina for the rest".
7. Typo "no balm" in the no-script fallback changed to "no smudge" (matching the script version).
8. "The notes for all six blocks" miscounted (five play blocks plus rests); reworded.
9. Footer claimed a quiz on "air, lips and the sound" that did not exist; the footer now points to quiz 0001 on this lesson's own objective, which was written with the lesson.
10. M3 box claim "after two years of that" (long sessions) not supported by the files; reworded to "two years back at the horn".
11. Unsourced "you have probably heard the first two names" softened to "may have heard ... in horn rooms".
12. Every figure caption already states the point of its figure; verified box widths for the longest labels in all four figures; verified all four figures' text fits their boxes after the fix to Figure 1.

## Source check

Every cited claim maps to a RESOURCES.md line opened this session (French horn, Embouchure, Donald Reinhardt, Jean-Baptiste Arban, Arnold Jacobs via the Embouchure quote, Pedal tone). The four stop checks and the 15/15 split are marked in the text as the routine's own arithmetic and taught practice, matching the plan's source column and the RESOURCES Gaps entry. External links: six Wikipedia articles (all fetched this session), r/horn and Trumpet Herald (fetch blocked in-sandbox, disclosed in the lesson itself).

## Budget

Plan target 4500 visible words (30 min). S4 and S7 came in slightly over their per-section budgets and S1/S2 slightly under; total is inside the plan's range, within the bench's 2700-6750 window. No section was cut for length. No deviation from the plan's section list; the worked-example check merge restored plan conformance rather than deviating from it.

## Interactivity

The Figure 2 timeline rows are buttons (role, tabindex, aria-label) revealing per-block listening goals via a plain inline script with unique ids; the no-script `<details>` fallback covers all blocks. The template's `data-check` script is unchanged. Click paths verified by reading: two data-check boxes, one timeline, one guard clause, no shared ids.
