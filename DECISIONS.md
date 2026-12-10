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

The quiz job is the pair I measured, because it is the one where the reviewer caught something the bench cannot see. Same job, same objective, same machine, one scenario each at `--only quiz`: without the quiz-reviewer the draft went straight to `quizzes/0001.json` for 329.1k tokens and 2.5 minutes, and with the reviewer and the two-pass cap it cost 964.6k tokens and 8.6 minutes, just under three times the tokens and three times the wall clock. The record shows what the money bought: 11 findings on the first pass and 7 still open when it hit the two-pass cap, one of them an option that restated the stem almost word for word, another a `distractors` object the key had left empty. The catch, and it is a big one, is that the bench cannot see any of that: key agreement was 1.00 with the loop and 1.00 without it, because two solvers agreeing with my own key says nothing about whether a learner can misread an item, so the loop's value is something only my own reading of the items can establish. Grading moved the same way, one pass, one finding applied, verdicts 1.00 against the true grades, but I cannot put a clean number on it because `c1-skills` was measured before the local engine cutover. The second catch is a clock one, and it is the larger cost: at `--jobs 3` and again at `--jobs 2` the quiz scenario ran past its 15-minute limit with the quiz still sitting in `drafts/`, and teach ran past its 45, so every run after this one goes one scenario at a time, which is 40 minutes a run instead of 15.

---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

TODO: your answer to prompt 3.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

TODO: your answer to prompt 4.

---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

TODO: your answer to prompt 5.

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

TODO: your answer to prompt 6.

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

TODO: your answer to prompt 8.

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

TODO: your answer to prompt 9.
