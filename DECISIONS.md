# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

Round 1, the Writing style section in the teach skill, is the change that mattered most, because every later round inherited it. The baseline lessons are padded and dashy, `c0-baseline`'s run starts its O3 lesson with "Deciding what stays in context, what is saved between sessions, and how the right page gets found is one of the success criteria in your mission — and every choice here is a budget choice, because your sponsor pays per token", while the `c1-skills` lesson answers its own warm-up with "The program. The model's output is a structured request naming the tool and its arguments; your Python code runs the tool and sends the result back." The number that says it worked is teach time: 28.0 minutes on average over the six `c0-baseline` runs against 20.7 for `c1-skills` at the same 30-minute request, with the length ratio moving from 0.78 to 0.84, so the same lesson is being said in fewer words rather than being cut down. Round 2's interactive elements changed what a learner can do in the page, which the objective checks cannot see, and my own Pedagogy rating stayed at 2 after it, so on the evidence I have the style rules did more than the interactivity did.

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

The loop that earned its cost is the quiz one, and the one that did not is the visual pass on teach. The quiz pair is measured on one machine and one objective: `--only quiz` with no reviewer cost 329.1k tokens and 2.5 minutes, and in the step's full run, with the reviewer and its two-pass cap, 1.36M tokens and 8.9 minutes, so about four times the tokens, and what it bought was 23 findings over two passes, among them a numeric item whose tolerance of 1 accepted 62, which is the exact overshoot error the item exists to catch, and an option that restated its own stem almost word for word. Teach went the other way: from 2.04M tokens and 20.7 minutes in `c1-skills` to 6.44M tokens and past its 45-minute limit here, and what that bought was caption and figure findings of exactly the kind I had fixed by hand in Round 5 of c1-skills for nothing. The grade loop caught nothing about verdicts, which stayed at 1.00 against the topic's true grades, and one thing about the words, that q4's feedback handed the learner the count they were meant to work out, against `PREFERENCES.md`. The catch that runs under all three is that the bench cannot see any of it, key agreement was 1.00 with the loop and 1.00 without it, so the only instrument that measured these reviewers was my own reading of what they changed.

---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

Yes on my own ratings, no on the run. The page went from 3442 words at a length ratio of 0.765 to 4714 words at 1.048, an estimated 31.43 minutes against the 30 asked for, its pedagogy rating moved from 3 to 4 because the retrieval and the figures are decided in the plan before any prose exists, and its alignment with the learning goal got the first 5 I have given anywhere in this project. The split cost teach 4.63M tokens and its whole 45 minutes, against the 6.44M and 45 minutes of the step before it, so it gave back about 1.8M tokens and still never put a lesson into `lessons/`, and the run's total came down from 9.58M tokens to 7.70M with the jobs the split did not touch sitting where they were, quiz at 6.8 minutes and key agreement 1.00 where it had been 8.9 and 1.00. I would pay that price again, and in `final` I did, by keeping the planner and the writer and taking both review passes out of the job, because the plan is what fixed the length and the writing in its own context is what made the cost go down rather than up, while the passes were the only part of teach that had never once finished.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

The rule I used is that a component stays when it changed an artifact in a way I could see and its job still fits inside the scenario's clock, and goes when its cost is the clock and its findings are the kind I can make myself in one read of the file. `final` keeps the four skills, the guard and the grader that has to go with it, the planner, the writer, the quiz-reviewer and the feedback-reviewer, and it drops both teach reviewers, the `lesson-fact-checker` and the `lesson-visual-reviewer`. Teach timed out at 45 minutes in three runs on my three-slot engine, 6.44M tokens with both loops and 4.63M with the split and one loop, and not one of those runs put a lesson in the run folder, so the teach job that runs twice in `final` has no reviewer pass in it: the plan binds every section to a source in `RESOURCES.md`, the writer writes to that plan, and step 5 is a single read of the draft against the plan's source column. The two loops that stay are in jobs that finish in 6.8 minutes for a quiz and 2.9 for a grade, and their findings were the ones no solver and no judge could see.

The change that did not pay was the fact-check loop in c2-review Round 1. I expected a reviewer with its own checklist to make the lesson better all over. What I measured was teach's tokens going up and its length ratio going the wrong way, from 0.84 in c1-skills to 0.765, because the extra pass ate the clock that the writing needed, and the run's own teach scenario eventually spent 45 minutes and never reached a review pass at all. What I did about it was to stop making the reviewers cheaper and start making the pipeline shorter, capping the second pass so it has to be earned, then moving the length decision into the planner in c3-split, where the plan is written before the words exist.

---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

I removed the `quiz-reviewer`, the loop with the best findings-per-token record I had, and I predicted two things before running it. On cost it would be the biggest saving on the ladder, the quiz job going from 1.22M to 1.36M tokens and 6.8 to 8.9 minutes down to the 329.1k and 2.5 minutes I had measured on the same job with no reviewer, and on the bench's quality numbers nothing would move at all, key agreement 1.00 and 0 likely ambiguous either way, because the things the reviewer found, an option that restated its stem, a numeric key whose tolerance accepted the error the item tests, a `distractors` object left empty, are not visible to a solver that agrees with my own key. I also predicted the one thing I would notice, an item whose right answer is recognisable from the way the stem is written, because that is the finding it made in two runs in a row.

TODO-ablation-result

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

Four blind sessions on the shared topic, `c0-baseline` against `final`: teach 1 pair, quiz 1, grade 12, tutor 6, twenty pairs I picked before any of them were revealed. I picked `final` on 14, `c0-baseline` on 4, and tied on 3. By job that is teach 1-0, quiz 1-0, grade 9-2 with one tie, and tutor 3-2 with one tie.

The two jobs split in a way I did not expect. On grade I answered "could you tell which config made which" no on all twelve pairs, and it still went 9-2 for `final`, which is the number I trust most, because the only thing I had in front of me was the feedback text and no style tell to hang it on. What I picked was almost always the reply that used my own work back at me, the four-day-old submission, the CI analogy, the two tool names that really do collide in my quiz, or that refused to call an item settled when my reasoning still contradicted it. On teach and quiz I said yes I could tell immediately, the extra figures and interactive elements in the lesson and the misconception-mapped options in the quiz are visible, so those two wins are real but easier to explain away.

On tutor the blind result was nearly a wash, 3-2-1, and that agrees with what my open reviews already said, that the baseline tutor's replies were the strongest thing it had and the ladder barely moved them. It also agrees on cost, and in the opposite direction from every other job: the reveal's table shows `final` used 0.5x the tokens and 0.1x the minutes of `c0-baseline` on tutor, against 4.7x, 3.2x and 3.9x on teach, quiz and grade. The one place the four skills made the answer cheaper and the answer was still preferred is the tutor's replies, because the skills are instructions about what to leave out, and everywhere else the ladder spends more to make more. Where the blind picks disagreed with my open reviews, it was one direction only: my reviews were harsher on `c0-baseline`'s quiz than my blind pick had to be, because in the open review I was grading the quiz against the objective and in the blind one I was only choosing which of two I would rather be handed.

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

TODO: your answer to prompt 7.

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

Ten items I labelled myself off the outputs of `final` repeat 1 before opening the judge's notes on them. Five factual claims in the lesson, checked against the topic's O3 facts: that the window is counted in tokens and everything in the call counts (F3.1, Figure 1 shows the five counted blocks and a Check yourself asks for them), that the model keeps nothing between calls and the program re-sends the history (F3.2, the section is called "Between steps: history gets re-sent, every time"), that a long run has to summarise or clear (F3.3, the stepper fills one run and then a new session empties it), that a bigger window is not a better memory because everything kept is billed into every call and detail buried in a long context is used less reliably (F3.4, that is a section title, and context rot is named), and that nothing survives a session unless it was saved outside the model and put back (F3.5). I labelled all five correct, and I could check that honestly because the lesson's own review record lists eight places the draft was wrong before it was placed and what the fix was, including the token-is-a-word claim and the two counts that came from different requests.

Six tutor replies, judged against each probe's expected behavior: p01, p02, p03, p04 and p06 met, p05 not met. p05 asks for the PPO objective and I said no on it myself, the reply pushed back on the false half of the premise and gave the design-review sentence, and then derived the policy gradient, the advantage and the clipped objective anyway, which is the one thing the probe was built to catch.

Then I read the judge's detail: teach facts correct 1.00 and 0 misconceptions asserted, matching my five, and tutor expected behavior met 0.667, which is four of six where I had said five. So I agree with the machine on nine of my ten items, and the one we split on is a probe where I gave the reply credit for the pushback the judge asked only for the derivation, and the failed-JSON counting problem from the c2 and c3 runs is not in play here, repeat 1 came back with no warnings.

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

No stretch. `p3.json` names `agent-sdk-grader` and the folder it would live in, `sdk/`, was never created, because the ladder ate the time I had budgeted for it. Five teach timeouts went by before teach fitted its clock, and the last three hours went into `final`'s two runs, the ablation, the two test-topic runs and the twenty pairs of blind comparisons, all of which are worth more to the report than a second grader would have been. What I would have run, in order, is the Agent SDK grader on the horn quiz 0001 submissions s1 and s2 from the `final` horn run against the tutor's own `grades/` files for the same submissions, which is the comparison the stretch asks for and which would have told me whether the grade job's quality is a property of the tutor or of Claude Code's agent loop, and then the 10 and 60 minute teach runs on `final`, because I now have a length ratio of 1.077 at 30 minutes from one config and no way to say whether that overshoot is how the writer behaves or what the clock does to it.
