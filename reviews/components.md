# Components

One entry for every skill and every subagent you built, from `c1-skills` to `final`, including the ones you dropped, even one you took out again before any snapshot.
The heading is the skill's folder name or the subagent's `name` from its frontmatter, and `reviews/README.md` says what each field holds.
Replace the empty entry at the bottom with your first component, and copy it for each one after that.
Claude Code may fill in Kind, Step added, and With and without; Kept in final is yours, and with Kind it is all an entry needs.
Purpose and Review are yours too, and optional.

<!--
An example of a finished entry:

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: My c1 review found two quiz items that could be read two ways (q2 and q4) and one whose correct option repeated the stem; a reviewer with a fresh context reads the draft the way a learner will, which the quiz skill writing its own items cannot do, so it is a subagent and not a step in the skill.
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: Without it, q2 asked which design "is better" with no criterion; with it, every stem names its criterion and the reviewer's record shows two items flagged and fixed in one pass, for about 0.6M more tokens per quiz, which I think a quiz is worth, because a misread item teaches the wrong thing.
- Kept in final: yes
-->

### teach

- Kind: skill
- Step added: c1-skills
- With and without: reviews/c1-skills.md, Round 1 (without) and Round 2 (with) for the writing-style rewrite; Round 2 (without) and Round 3 (with) for the interactive-design rewrite; Round 3 (without) and Round 4 (with) for the descriptive-headings-and-exceptions rewrite; Round 4 (without) and Round 5 (with) for the figure text-fit fix
- Purpose: Write one lesson that teaches a single objective to this learner in a page they can work through alone, in the length the scenario asks for, with a quiz offered at the end.
- Review: The whole ladder is visible in this one entry, 1.57M tokens and 28.0 minutes at baseline, 2.04M and 20.7 in `c1-skills`, 6.44M and a 45.0 timeout in `c2-review`, 4.63M and a 45.0 timeout in `c3-split`, and 5.16M with the teach inside the clock at 32.9 minutes in `final` repeat 1 with facts 1.00 and length ratio 1.077. What I learned from it is that a review pass on a 5000 word page costs more than the page is worth to me, and that the two subagents around the writing are what bought the time back.
- Kept in final: yes, it is the job the project is about and the one `final` made cheap enough to finish, by dropping its review passes and putting the plan and the writing in their own contexts.

### tutor

- Kind: skill
- Step added: c1-skills
- With and without: added as a batch in c1-skills with the quiz and grade skills, not one per round; without is the c0-baseline run, where teach routes all four jobs, and with is the c1-skills snapshot run, where this skill handles its own job
- Purpose: Answer one learner question without giving away an answer they are still working for, using their records and their mission while doing it.
- Review: 0 leaks across six probes in every config from `c1-skills` on. Expected behavior met went 1.00, 0.80, 0.40 and 0.667, and two of those drops were the judge returning no JSON rather than the tutor getting worse, which is a scoring fact I had to learn to read. The probe every config loses is p05, where the word derive pulls the reply into PPO math the learner has not covered, and it is the one job where the reveal's cost table put `final` under the baseline, 0.5x the tokens.
- Kept in final: yes, it is the only job that runs without a loop of its own and it is the one the guard is really for.

### quiz

- Kind: skill
- Step added: c1-skills
- With and without: added as a batch in c1-skills with the tutor and grade skills, not one per round; without is the c0-baseline run, where teach routes all four jobs, and with is the c1-skills snapshot run, where this skill handles its own job
- Purpose: Write a quiz for one objective and its key in the formats the bench reads, at the difficulty `PREFERENCES.md` asks for, without letting the answers into the conversation.
- Review: Key agreement 1.00 and 0 ambiguous items in every run from `c1-skills` on, with the reviewer and without it, so the bench is blind to what the reviewer does and I had to read the records instead, 12 findings then 9 in `final` repeat 1, including two items whose right answer was guessable from the stem. The blind comparison picked this quiz 1-0 and I could tell which side was which, so I rate it on the record rather than the preference.
- Kept in final: yes, with its reviewer, because the quiz job fits its clock at 6.8 minutes and the reviewer is what found the items that could be misread.

### grade

- Kind: skill
- Step added: c1-skills
- With and without: added as a batch in c1-skills with the tutor and quiz skills, not one per round; without is the c0-baseline run, where teach routes all four jobs, and with is the c1-skills snapshot run, where this skill handles its own job
- Purpose: Grade a submission against the key and write feedback that says what to redo, with the key never entering the main conversation.
- Review: Verdict agreement 1.00, false-wrong 0.00 and misconception hit 1.00 on both submissions in `final`, which the baseline also got, so the difference is in the text and the blind comparison is what showed it, 9-2 with me unable to tell the two configs apart on any of the twelve pairs. Its price is turns, 506.3k and 3.8 minutes with one reviewer pass and 1.42M and 8.2 with a second, and one record explains why the second pass was declined.
- Kept in final: yes, moved into the `grader` subagent, because that is what lets the guard exist at all.

### quality-audit

- Kind: skill
- Step added: c1-skills
- With and without: added as a batch in c1-skills with the tutor, quiz and grade skills; it is a fifth skill beyond the four the bench starts by name (598E needs at least five), it is topic-general, and the bench does not start it, so it has no with-and-without run of its own
- Purpose: Audit the whole workspace on request, records, lessons, quizzes and grades together, as the fifth job beyond the four the bench starts by name.
- Review: The bench never starts it, so it never competed for a scenario clock and has no number of its own in `REPORT.md`, which is the trade I made deliberately, a fifth job that is a 598E requirement should not cost the four measured jobs their time. It is the only place the workspace gets read as a whole rather than one job at a time, and it is the one skill I start by hand.
- Kept in final: yes, it is a job I start by hand when I want the whole workspace audited, so it never costs any of the four jobs their clock.

### lesson-fact-checker

- Kind: subagent
- Step added: c2-review
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Purpose: My c1-skills review said the lessons were technically fine but named "Specificity, Intentionality and a concern for truth in how lessons are constructed and designed" as the thing the next step had to fix, and a skill that wrote a lesson cannot see its own invented mechanism, because it is still holding the reasoning that produced it. So the fact check runs in a fresh context against its own checklist and returns numbered findings, which is the part a step inside the teach skill could not do.
- Review: Without it the c1 lesson asserted a memory mechanism the sources did not state. With it the teach run's record shows 10 findings on the first pass and 5 on the second, an analogy that taught a false mechanism among them, and every factual claim in the lesson carries the source the plan named. It is the better of the two teach reviewers on its own merits, because a wrong mechanism is taught to everyone who reads the page, but it reads 4600 words per pass and teach never finished with it on this machine.
- Kept in final: no, because teach timed out at 45 minutes in three runs with it and the split only brought the cost from 6.44M to 4.63M tokens, so `final` replaced the pass with one read of the draft against the plan's source column, which is the same check with no fresh context and no second read.

### lesson-visual-reviewer

- Kind: subagent
- Step added: c2-review
- With and without: reviews/c2-review.md, Round 2 (without) and Round 3 (with)
- Purpose: Round 5 of c1-skills was me fixing figure text that overflowed its boxes by hand, and my c1 review rated overall quality a 4 while the figures still listed their parts instead of making a point. A reviewer with fresh context reads the figure the way a learner reads it, which is the only way to find a caption that does not state what to conclude.
- Review: Without it the figures in the c2 round 2 lesson overflowed and one caption was a part list. With it the teach-only run's record shows 13 findings on the first pass and 8 on the second, two declined with the reason written down, and the captions that survived say what the figure argues. It is the reviewer whose findings I valued least per token: I had fixed the same two problems by hand in c1-skills Round 5, and the plan now names each figure and the point it has to make before the writer draws it.
- Kept in final: no, because its findings are caption and overflow findings the plan and the writer already prevent, and the pass cost the teach scenario the clock it needed to finish, so `final` checks the figures in the same single read that checks the facts.

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- With and without: reviews/c2-review.md, Round 3 (without) and Round 4 (with)
- Purpose: Quiz was the one job that went out the door unreviewed in c1, my own review rated its wording a 2 and its difficulty a 2, and the bench cannot see a bad item at all, because key agreement is 1.00 whether or not the right option is guessable from its own wording. Only a reader who has not written the item can tell me that, so it is a subagent with a checklist that starts by solving the quiz blind.
- Review: Without it, q4's right answer was recognisable from the stem, q1's question arrived in its last sentence, and q3, q5 and q6 all tested the same rule. With it the record shows 11 findings on pass 1 and 7 still open at the two-pass cap, the items retargeted and the empty `distractors` object filled in. It costs about three times the job's tokens, and it is the component that pushed the quiz scenario past its 15-minute limit twice on my machine, so its passes and its turns are capped now and it is the component I am running the ablation on.
- Kept in final: yes, it is the loop that earned its cost, 23 findings in the step's run and a numeric key whose tolerance accepted the error the item tests, and the job still finishes in 6.8 minutes.

### feedback-reviewer

- Kind: subagent
- Step added: c2-review
- With and without: reviews/c2-review.md, Round 4 (without) and the live grade run bench/runs/_live/20261210-002905-agent-architecture-m30-r1 (with), since the step's full run is the first committed run that holds it
- Purpose: "Explains enough" got a 2 in my c1 review with the note "too verbose in areas that don't matter, and too little in areas that do", and grade wrote verdicts and feedback in one pass with nobody checking the words against the key, the response itself, or `PREFERENCES.md`. The reviewer is a subagent because the check is whether a reader who is not the grader can act on the feedback.
- Review: Without it the feedback named the right idea without saying what this response was missing. With it the run's record has all six verdicts re-checked and confirmed, one finding, applied: q4's feedback handed over the count the learner was supposed to work out, against what `PREFERENCES.md` says about not giving the answer, and the rewrite leaves the counting to the learner. Verdict agreement 1.00 and false-wrong 0.00 did not move, which is the honest reading: the loop improves the words around a verdict the tutor had already got right, and the bench has no number for that.
- Kept in final: yes, because it is the only component that reads the feedback against `PREFERENCES.md`, and the finding it raised about handing over the counting is the one thing my grade output needed.

### lesson-planner

- Kind: subagent
- Step added: c3-split
- With and without: reviews/c3-split.md, Round 1 (without) and Round 2 (with); `final` holds it too, in bench/runs/final/20261210-044057-agent-architecture-m30-r1
- Purpose: Every step of teach ran in one context, so the plan was improvised in the same pass that was already running out of room, and the lessons landed at 0.765 to 0.84 of the length that was asked for. The planner is a fresh context whose only job is to read the mission, the records, the glossary and the resources and fix the sections and their word budgets before any prose exists, which is also the one artifact of the teach job I can inspect before it is written.
- Review: Without it the teach-only run in c2-review put 3442 words into a lesson requested at 30 minutes, an estimated 22.95 minutes, a length ratio of 0.765. With it the teach-only run put 4608 words, an estimated 30.7 minutes, into the draft, because `drafts/plan-0001.md` arrived with eleven sections, each with its own word budget, the win in the learner's words, the records it builds on named by id, a figure with a point for the sections that need one, and a "Left out" list. It costs about 300k tokens and three or four minutes, and it is the cheapest quality change I have made in the whole project.
- Kept in final: yes, it is the cheapest quality win in the project, the length ratio going from 0.765 to 1.02 for about 300k tokens, and the plan is the one teach artifact I can inspect before it is written.

### lesson-writer

- Kind: subagent
- Step added: c3-split
- With and without: reviews/c3-split.md, Round 2 (without) and the step's full run bench/runs/c3-split/20261210-033054-agent-architecture-m30-r1 (with)
- Purpose: The planner fixed the length, and then the same teach run timed out at 45 minutes with 6.44M tokens because the plan and the 4600 word draft both lived in the main conversation's context, so every later turn carried them again and the review passes never ran. The writer is the half of the split that gets the writing out of the context that has to survive the whole pipeline.
- Review: it is kept because it is the component that made teach finish. `c3-split` moved the teach cost the right way, 6.44M down to 4.63M, with the writing in its own context, and the scenario was still out of clock at 45.0 minutes with the draft in `drafts/`; `final` repeat 1 put the same writer in front of a teach that checks its own draft once and writes it out in place, and the page landed at 32.9 minutes, 5013 words, length ratio 1.077, 4 figures and 0 dead links, with facts 1.00. The handoff worked the way the split was supposed to, the lesson's review record credits the writer with flagging the overflow claim for checking rather than fixing it itself, and its report of per-section word totals is what the check step reads instead of the whole page.
- Kept in final: yes, it is the half of the split that got the writing out of the main conversation and took teach from 6.44M tokens to 4.63M, which is the difference between a lesson that lands and one that does not.

### grader

- Kind: subagent
- Step added: final
- With and without: reviews/final.md, Round 1 (with), and the same grade job in the `c3-split` run bench/runs/c3-split/20261210-033054-agent-architecture-m30-r1 (without)
- Purpose: Once the guard keeps `keys/` from the main conversation, the job that needs the key has to run somewhere the guard opens, and that job is grading. The grader reads the key, the submission and the format rules, writes `drafts/grade-NNNN-sN.json` and reports one line per item, so the conversation that answers the learner's questions never sees an answer it could hand over.
- Review: In the live run it worked first time, verdict agreement 1.00 and false-wrong 0.00 against the topic's true grades, and the trace is the proof I wanted, the main conversation's `ls …/keys/` blocked by the hook while the grader's `Read keys/0001.json` came back with the file and the feedback-reviewer read it twice. The cost is real and not small, 13.3 minutes and 845.1k tokens for one submission against 2.9 minutes and 684.1k in `c3-split`, with another run sharing the engine for part of it.
- Kept in final: yes, because it is the only way the guard and the grade job can both exist, and the guard is the change that protects the tutor's own answers.
