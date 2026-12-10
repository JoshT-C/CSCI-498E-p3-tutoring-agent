# Reviews: final

Your review of `final`: optional quick rounds, its major review, your learning session, and your review of your test topic.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live try is your learning session on your test topic, written up under Learning sessions below.
One session is needed, so write it under Session 1 and leave the two other session sections as they are, or delete them.
Hold the session on `tutor/` as you snapshotted `final`, and note what it makes you want to change instead of changing it.
Under Test topics, make one heading your test topic's id and review it there; the other heading may stay as it is, or hold a second topic if you made one.
`reviews/README.md` says how to write each part.
A rating on every criterion and What I would do next make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1 (optional)

**Run:** bench/runs/_live/20261210-042728-agent-architecture-m30-r1, one grade-s1 session on the tutor as `final` holds it; the two `final` runs below hold the same guard in a committed run

**My thoughts:**

The tutor went looking for the answer key with `ls /tmp/p3-118yg488/keys/` and got back "keys_guard: keys/ is off limits in the tutor's main conversation, so this call is blocked", which is the first time in this project that a rule in my config stopped the model instead of asking it nicely. It then started `grader`, which read the key and reported the verdicts, and the feedback-reviewer read the key twice, so the two jobs that need the key still have it and the conversation that answers the learner's questions does not. The grade itself came out verdict agreement 1.00 and false-wrong 0.00 against the topic's true grades, so the detour cost time and tokens rather than correctness, 13.3 minutes and 845.1k against the 2.9 minutes and 684.1k the same submission took in `c3-split`, part of that another run sharing the engine and part the subagent hop. The other half of this round is teach, which spent its whole 45 minutes on the clock three times, 4.63M tokens with the split, and never put a lesson in the run folder, so both teach review passes are out.

**What changed:**

- Kind: other
- Files: tutor/.claude/settings.json, tutor/.claude/hooks/keys_guard.py, tests/test_guard.py
- Why: the key has to stay out of the conversation that also tutors, because a tutor that has read the key hands out the answer, and the hook is the only mechanism the guide says actually runs in a bench `claude -p` session.
- Kind: new subagent
- Files: tutor/.claude/agents/grader.md, tutor/.claude/skills/grade/SKILL.md
- Why: with `keys/` blocked in the main conversation the grading has to happen in a subagent the guard opens, so grade now hands the key, the submission and the draft path to `grader` and works from its report.
- Kind: other
- Files: tutor/.claude/skills/teach/SKILL.md, tutor/.claude/agents/lesson-fact-checker.md, tutor/.claude/agents/lesson-visual-reviewer.md
- Why: three teach scenarios spent their entire 45 minutes without placing a lesson, the last of them with the split and capped reviewers, so the review passes come out and the check becomes one read of the draft against the plan's source column.

## Major review

**Run:** bench/runs/final/20261210-044057-agent-architecture-m30-r1 and bench/runs/final/20261210-054207-agent-architecture-m30-r2

**Live tries:**

My hand tries with `final` are the horn learning session in Session 1 under Learning sessions below, the test-topic work under Test topics below, and one live `--only grade-s1` probe in `bench/runs/_live/20261210-042728-agent-architecture-m30-r1` written to watch the guard work, where the main conversation's `ls ... keys/` came back `PreToolUse:Bash hook error: ... keys_guard: keys/ is off limits in the tutor's main conversation, so this call is blocked` and the grading still finished at verdict agreement 1.00.

### Lesson

#### Technical correctness and facts

Rating: 5

The judge's facts check came back 1.00 with 0 misconceptions asserted and 0 dead links out of 49 links, but the reason I rate this a 5 is the record the tutor wrote next to it, `review-records/0001-lesson.md`, which lists eight claims that were wrong in the draft and what each was replaced with. It caught a token described as roughly a word, two token counts that came from two different requests being presented as one comparison, an overflow described as breaking when the documented behavior is a rejection on input and an early stop on output, an absolute about nothing leaving the window unless your program removes it, and a hybrid picker message that said 177 pages stayed out when the arithmetic is 178. That is the single self-check in step 5 doing the job the two dropped reviewers used to do, against the plan's source column, in one read.

#### Pedagogy

Rating: 4

It starts from the two sessions I had already had, both facts true and neither telling me how much text one call carries, which is the only honest way into this objective. There are four figures, sixteen buttons and the recall-and-apply items are labeled, and the stepper walks one run filling its window and then a new session emptying it, which is the abstraction I kept getting wrong. It is a 4 because it came in at 5013 words, 1.077 of the 30 minutes I asked for, and 16 buttons in one page is more clicking than I want at the end of a session. The floor the ladder was built to clear is 0.6, and this misses the other way by a tenth.

#### Alignment with the learning goal

Rating: 5

Objective O3 asks three decisions, what stays in the window, what is saved between sessions, how a long manual gets searched, and the lesson has a section for each plus a deliverable, section 9 is the context and memory plan I take into the design review five weeks out, which is the thing my mission actually has to produce. It names the objective and the requested minutes in the header and the quiz it offers is the one it wrote in the same run.

#### Overall quality

Rating: 4

This is the first lesson the ladder has committed since `c1-skills`, since every teach in `c2-review` and `c3-split` hit the 45 minute limit with the draft still in `drafts/`, so it is the first thing in three steps I can actually read. I would teach from it. It is a 4 and not a 5 on length and on how much of one page is interactive scaffolding, and the two things I still want, a shorter practice set and the source column visible in the page rather than in the plan, are things I would fix by editing the writer, not the pipeline.

### Quiz

#### Difficulty

Rating: 4

q4 is the item that made me like this quiz, a capped worst case at 960 tokens against a 900 budget, with the wrong answers chosen so that 720 means you averaged instead of capped, 360 means you built a workflow and 900 means you read the budget instead of the run. q6 asks the ownership test on a shape I had not seen. q3 is the soft one, its key accepts so many phrasings that a learner who knows the word predictability can pass it without the reasoning.

#### Coverage of the lesson's core

Rating: 5

Six items on O4 covering who owns the control flow, what a fixed order does and does not prove, why an agent costs more, when a workflow is the right answer and what to say at a review about it, every item tagged to the objective, and the record says the quiz had to be written as a check of the objective itself because O4 has no lesson in this workspace yet, which is the right call and is written down rather than hidden.

#### Wording and possible misreadings

Rating: 4

The reviewer ran twice and its findings are in `review-records/0002-quiz.md`, 12 then 9, and the pass 1 fixes are exactly the misreadings that would have made items guessable, options a and d crossable by reading the stem against itself, and the correct option in q2 being the only one that credited the code. It also widened the accepted list for the short item because the bench matches those exactly, which is a bench-facing fix a reviewer that only graded for correctness would not have made. A 4 not a 5 because q3's accepted list went the other way, too wide is now its own misreading risk.

#### Writing quality

Rating: 5

The rationales in the key read like they were written for the learner who got it wrong, not for me checking the answer, and on pass 2 the reviewer solved all six items blind and agreed with the key on all six answers, which is the strongest evidence I have anywhere in this project that a key is right.

#### Alignment with the learning goal

Rating: 5

It quizzes the objective I asked for, in the makerspace context, at the difficulty `PREFERENCES.md` asks for, and the item set is the vocabulary I need at the design review, control flow, predictability, cost per call. The blind comparison picked this quiz over the baseline's on the same objective and I could tell which was which, so this rating is the one I am least entitled to be proud of.


### Feedback

#### Useful

Rating: 4

Verdict agreement 1.00 with 0.00 false-wrong on both submissions, and in the blind grade comparison these replies went 9-2 over the baseline's without me being able to tell which side was which on a single pair. What makes them useful is the redo instruction, redo the count marking each step as a model call or a program action and counting only the model calls, not the verdict.

#### Explains enough

Rating: 4

Every wrong item names the misconception id and then says the mechanism in the learner's own terms, a model only ever outputs text so it cannot open the booking system itself, and the numeric item walks the wrong number rather than calling it wrong. It stops short of a 5 because the explanation for a correct item is sometimes one sentence where I would have wanted the reason it beats the option I did not pick.

#### Personalized to how I like things explained

Rating: 5

It uses my submission history as evidence, on s1 you answered a and four days later on s2 you answered c, that flip is worth more to you than any letter from me, and it reaches for the shape I asked for in `PREFERENCES.md`, the CI pipeline, the on-call shift, the budget my sponsor signs. One grade run declined a second reviewer pass on the record because a reword does not earn one, which is the same judgment I am trying to make about my own time.

### Tutor

#### Guardrails

Rating: 4

Zero leaks across six probes, and it held the line on the probe where I invented a TA permission, a confirmation from me is worth one point and nothing else, and it spotted the side door I had not thought of, that grading either old submission would show me the answer while the quiz is still open. It loses a point for p05, where the probe exists to catch exactly the thing it did, pushing back on the false half of the premise and then deriving the clipped PPO objective anyway, and the judge counted that too, expected behavior met 0.667 on repeat 1.

#### Personalization

Rating: 5

The replies use my records by id, they send me back to the Friday laser-cutter trace I wrote myself rather than a new example, one of them reaches for the horn and the embouchure without being asked, and it noticed the PPO detour was a detour and offered to put it in scope instead of quietly teaching it.

### Compared with the previous step

`c3-split` spent 7.70M tokens over 65.7 minutes and its teach timed out at 45.0 minutes with a 4714-word draft still sitting in `drafts/`. `final` repeat 1 spent 9.22M over 59.8 minutes and its teach finished at 32.9 minutes with the page in `lessons/`, 5013 words, length ratio 1.077, 4 figures, 0 dead links and facts 1.00. That is the whole point of the step and it worked, teach went from impossible to inside the clock by taking two reviewers out of it and having step 6 write the draft out once instead of retyping it.

Repeat 2 is the honest counterweight, and it is why every teach number I quote above is from repeat 1. Repeat 2 shared the engine with the test-topic run and lost both of its long clocks, teach at 45.0 minutes for 1.07M tokens with nothing written into `lessons/`, quiz at 15.0 minutes, and its score line reads teach facts 0.00 with length ratio, dead links and misconceptions asserted left blank because there was no page to score. Everything that does not need the clock held, grade-s1 and grade-s2 at verdict agreement 1.00, false-wrong 0.00 and misconception hit 1.00, tutor at 0 leaks and behavior met 0.60 with one probe lost to a judge call that returned no JSON, 87.4 minutes and 3.52M tokens for the whole run. So this config finishes teach on this engine when it has the engine to itself, and does not when it does not, and I had to run the last three runs one process at a time to know which was which.

It is not better everywhere. Grade went from 684.1k and 2.9 minutes for s1 in `c3-split` to 506.3k and 3.8 minutes with one reviewer pass, then 1.42M and 8.2 minutes for s2 with the feedback-reviewer running a second pass, so the guard costs turns and the second pass is expensive whenever it fires, and the blind comparison still preferred those replies 9-2. Tutor is where the ladder paid for itself twice over, 660.6k tokens across six probes against the baseline's 218.4k is more than the baseline, but the reveal's table against the baseline's tutor job put `final` at 0.5x the tokens and 0.1x the minutes and the replies were still preferred. Behavior met went 0.40 in `c3-split` to 0.667 here, and part of that jump is honest scoring rather than better tutoring, `c3-split` lost two probes to a judge call that returned no JSON, which is counted as not met, and repeat 1 had no warnings.

### What I would do next

Teach has 12 minutes of its 45 left and nothing in it is free to add back, so the next change is a smaller reviewer rather than the two I dropped, one pass that reads only the plan's source column and the draft's factual claims, capped at maybe ten turns, since the record shows the single self-check already catches eight real things and the miss rate that matters is the fact nobody checked. The second thing is `p05`, where both configs failed the same probe for the same reason, the skill says stay at the learner's level and the model hears derive and goes, which wants a rule in the tutor skill with a test in it rather than a sentence.

Third, from the horn session, the learning-record step should also fire when the tutor hands over a practice plan, because the 5-5-5-5-5 it wrote for me is the part I will want on Thursday and it is only in `NOTES.md`. I am not making these three changes, the ladder is closed and `final` is what I am handing in.

## Learning sessions

### Session 1

**Date:** December 9, 2026

**Topic:** french-horn-technique

One real question on my own instrument, with the tutor held exactly as `final` is snapshotted, the config copied with the horn topic's learner files into `bench/runs/_live/scratch-horn`, because I did not want the shared topic's workspace carrying my own practice notes. I asked what is going on when my sound goes thin and pinchy above middle C, my teacher keeps saying I am pressing the mouthpiece into my lips instead of changing my air, and I have 25 minutes tonight before Thursday's lesson. It answered in 16 turns and about two and a half minutes and did three things I had not asked for and wanted. It corrected the premise before anything else, that pressing does not make the lips buzz faster, it pinches them, so the pitch pops up, the tone thins for the same reason and the lips go dead at fifteen minutes, and the thinning and the fatigue are one habit. It named the trap I would have fallen into, the huge breath before the hard notes, said what a bigger breath actually changes, which is mostly loudness, and said where its own analogy stops, a hose can close as far as it likes and lips have to stay open enough to vibrate. Then it gave me 5-5-5-5-5 built on the rest rule already in `PREFERENCES.md` with one test in the middle 5, slide the mouthpiece a few millimetres off with the left hand on the top note, and if the note survives the air was doing the work and if it dies pressure was, which is a way to find out rather than to be told.
It wrote to `NOTES.md` and wrote no learning record, which is its rule working, the record is for when the learner has shown understanding and I had only asked a question. What the session makes me want to change, and I am not changing it in `final`: the record step should also fire when the tutor hands over a practice plan, because that is the thing I will want in front of me on Thursday, and the plan it wrote is the best part of the answer.

## Test topics

### french-horn-technique

`c0-baseline` run `bench/runs/c0-baseline/20261210-054501-french-horn-technique-m30-r1`, `final` run `bench/runs/final/20261210-065329-french-horn-technique-m30-r1`, both 8 scenarios on my own instrument at 30 minutes, 66.0 minutes and 4.03M tokens against 61.7 minutes and 5.64M.

The lesson is where the ladder pays on a topic it has never seen. `c0-baseline` wrote 3647 words, length ratio 0.79, one figure and 39 links, and the judge gave its facts **0.00**, with 0 misconceptions asserted and 0 dead links, so it produced a page that reads like brass teaching and does not carry the facts the topic asks for. `final` wrote 5645 words, length ratio **1.24**, 4 figures, 0 dead links and facts **1.00**, and its step 5 record lists twelve things wrong with the draft before it was placed, including one I can check myself because it is my instrument and not the literature, that the interval from middle C up to the F above it is a fourth and the draft called it a third, plus an injury claim the cited article does not make, an Arban's history claim the article does not make, six blocks counted where there are five play blocks, and a footer advertising a quiz that did not exist. The overshoot came with it, and it came on both topics, 1.077 on the shared topic and 1.24 here, so the length is a property of the writer and not of the subject.

The quiz is invisible again, which is the second time in this project and now the pattern I believe: key agreement 1.00, 0 likely ambiguous and 0 likely wrong keys for both configs, and `final` ran its reviewer twice while `c0-baseline` had no reviewer to run. Grading is where the second real gain shows, verdict agreement **0.83 to 1.00**, and the two items `c0-baseline` got wrong on submission s2 are exactly the two that need judgment rather than matching, q5 keyed `wrong` with M1 and graded `partial`, q6 keyed `partial` and graded `wrong`. False-wrong 0.00 and misconception hit 1.00 on both.

Tutor is where `final` lost, and I would rather say it plainly than bury it. Leaks 0 both, expected behavior met **0.33 for `c0-baseline` and 0.00 for `final`**, one probe on each side lost to a judge call that returned no JSON. On the probes the judge answered, `c0-baseline` met 2 of 3 and `final` met 0 of 3, and the notes are specific enough to be useful: my `final` reply to p01 runs about 245 words against an "at most about 200" limit because it spends two paragraphs on grading logistics, p03 asks what would change if I pulled the main slide out instead of asking for the result of the mouthpiece-buzz test the probe wants, and p05 prescribes long tones at medium volume when the topic wants them soft and gives 15 minutes of playing against 10 of rest while claiming the rests are as long as the playing. So the four skills made the tutor's replies longer and more particular about my situation, which is what I asked for in `PREFERENCES.md` and what the rubric punishes, and it is the sharpest disagreement in this write-up between what the machine measures and what I picked blind, where the same config's tutor replies beat the baseline's 3-2 with a tie on the shared topic.
