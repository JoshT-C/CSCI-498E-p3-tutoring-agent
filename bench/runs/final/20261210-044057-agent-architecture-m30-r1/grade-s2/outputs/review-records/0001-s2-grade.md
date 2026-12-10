# Review record: grades/0001-s2.json

The feedback-reviewer ran two passes, the maximum. No verdict or misconception id changed at any point: q1 correct/null, q2 correct/null, q3 wrong/M6, q4 partial/M4, q5 correct/null, q6 partial/null. Both passes confirmed those against `keys/0001.json`.

The grader drafted to `drafts/grade-0001-s2.json`. Pass 1 reviewed that draft and returned 13 findings. I revised the draft against all of them. Because the revision changed facts the feedback stated, pass 2 was earned, and it returned 7 more. I fixed those and wrote the final grade.

## Pass 1 (F1-F13)

- F1 q4: the draft said nothing in Riley's sentence had the model running tools, which is the opposite of what Riley wrote. Fixed: the feedback now quotes the shape of Riley's claim, one tool per call.
- F2 q2 and summary: "one you fixed" was unsupported, since q4 in the same submission still shows M4. Fixed: q2 now says the option level is better and the belief is not settled.
- F3 q6: "your first pass had this fully right" was false; s1 also claimed the model remembers its earlier tool choice on its own. Fixed: that claim is now named, and the gap is left open for the memory session.
- F4 summary: three different misses were filed under the model/program split. Fixed: q3 and q6 are now stated as separate misses.
- F5 q4: no action, it ended on an analogy. Fixed: rewrite the sentence with the program as the subject.
- F6 q4: "the number comes out 4 either way" is not true of M4 in general; the key maps that belief to 1, and Riley's s1 answer was 1. Fixed: the feedback now uses Riley's own 1 as the counter-example.
- F7 q5: the mechanism sentence named no actor. Fixed: the program puts the result in the next input.
- F8 q1: "a bigger context window just makes one call better" was loose, and used a term Riley cannot define. Fixed: a longer prompt or larger model changes what one call can hold or say.
- F9 q3: one 45-word sentence held three ideas. Fixed: split into short sentences.
- F10 q6: one sentence held the verdict, the correction, the parameter list and the counter-example. Fixed: split, counter-example moved up.
- F11 q5: "the piece every later topic builds on" was an unverifiable absolute. Fixed: dropped here, and the next step appears in the summary instead.
- F12 file: spaced hyphens doing dash duty in all six items and the summary. Fixed: commas, colons, periods and parentheses throughout the final file.
- F13 file: the "model proposes, program executes" line appeared three times with nothing to do with it. Partly kept on purpose: the split is the one idea this grade exists to fix, so it is stated in several items, but each time about a different facet, and the summary now turns it into a test instead of repeating it as a slogan.

## Pass 2 (F14-F20)

Pass 2 first verified the new claims against the key and both submissions: Riley's s1 q2 option, Riley's s1 answer of 1 on q4, the s1 q6 memory claim, the rule that nothing carries over between calls unless the program puts it in the input, the claim about a longer prompt or larger model, and q3's "all 40 steps are still in its context". It found one new factual error and six wording problems.

- F14 q3: six sentences, and one explained an option Riley did not pick using the untaught context window. Fixed: that sentence is cut. I kept five sentences rather than the guide's two to four, because this is the item with the live misconception and each sentence carries one idea.
- F15 q6: "can point two ways" then listed three, and a training record is a different tool, not a second meaning of check_calendar. Fixed: the comparison is now check_calendar against check_training_record.
- F16 q6: three ideas in one sentence, with the mechanism as a trailing clause. Fixed: "Nothing carries over between calls unless the program puts it in the input" now stands alone.
- F17 q5: the closing sentence chained the s1 comparison, what made s2 complete, and a signpost to untaught material. Fixed: it ends at "complete answer".
- F18 summary against q2: the summary listed q2 as solid while q2's own feedback said it was not settled. Fixed: the summary now qualifies q2 as correct at the level of picking an option.
- F19 q1: "something else runs it" left the actor unnamed in the one place the whole grade is trying to name it. Fixed: the program runs it.
- F20 summary: a meta-voice sentence about how the grade was organised, with two unrelated misses behind its colon. Fixed: three plain sentences, one per miss.
