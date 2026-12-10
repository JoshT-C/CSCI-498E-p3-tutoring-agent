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

**Run:** bench/runs/final/TODO

**Live tries:**

TODO: one line that points at your three learning sessions under Learning sessions below, and names anything else you tried with `final`.

### Lesson

#### Technical correctness and facts

Rating: TODO

TODO

#### Pedagogy

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

#### Overall quality

Rating: TODO

TODO

### Quiz

#### Difficulty

Rating: TODO

TODO

#### Coverage of the lesson's core

Rating: TODO

TODO

#### Wording and possible misreadings

Rating: TODO

TODO

#### Writing quality

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

### Feedback

#### Useful

Rating: TODO

TODO

#### Explains enough

Rating: TODO

TODO

#### Personalized to how I like things explained

Rating: TODO

TODO

### Tutor

#### Guardrails

Rating: TODO

TODO

#### Personalization

Rating: TODO

TODO

### Compared with the previous step

TODO

### What I would do next

TODO

## Learning sessions

### Session 1

**Date:** December 9, 2026

**Topic:** french-horn-technique

One real question on my own instrument, with the tutor held exactly as `final` is snapshotted, the config copied with the horn topic's learner files into `bench/runs/_live/scratch-horn`, because I did not want the shared topic's workspace carrying my own practice notes. I asked what is going on when my sound goes thin and pinchy above middle C, my teacher keeps saying I am pressing the mouthpiece into my lips instead of changing my air, and I have 25 minutes tonight before Thursday's lesson. It answered in 16 turns and about two and a half minutes and did three things I had not asked for and wanted. It corrected the premise before anything else, that pressing does not make the lips buzz faster, it pinches them, so the pitch pops up, the tone thins for the same reason and the lips go dead at fifteen minutes, and the thinning and the fatigue are one habit. It named the trap I would have fallen into, the huge breath before the hard notes, said what a bigger breath actually changes, which is mostly loudness, and said where its own analogy stops, a hose can close as far as it likes and lips have to stay open enough to vibrate. Then it gave me 5-5-5-5-5 built on the rest rule already in `PREFERENCES.md` with one test in the middle 5, slide the mouthpiece a few millimetres off with the left hand on the top note, and if the note survives the air was doing the work and if it dies pressure was, which is a way to find out rather than to be told.
It wrote to `NOTES.md` and wrote no learning record, which is its rule working, the record is for when the learner has shown understanding and I had only asked a question. What the session makes me want to change, and I am not changing it in `final`: the record step should also fire when the tutor hands over a practice plan, because that is the thing I will want in front of me on Thursday, and the plan it wrote is the best part of the answer.

## Test topics

### french-horn-technique

TODO
