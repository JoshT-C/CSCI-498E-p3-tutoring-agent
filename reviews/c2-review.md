# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c1-skills/20261209-072921-agent-architecture-m30-r1/

**My thoughts:**

The largest aspect that needs to be changes is establishing a concern for truth within the tutoring agent, this should include some form of "fact-base" with deterministic answers and learning outcomes a model can point to. Areas where the model has succeeded in this obective in the past has been pointing directly to Claude Code Documentation as references.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-fact-checker.md, tutor/.claude/skills/teach/SKILL.md
- Why: The thoughts named concern for truth as the largest gap, with a fact base the model can point to and documentation such as the Claude Code docs as the reference it has succeeded with; the teach job now drafts in drafts/, has the lesson-fact-checker read the draft in a fresh context and check every factual claim against a named source, revises at most two passes, writes the final lesson once, and records what changed in review-records/.

### Round 2

**Run:** bench/runs/_live/20261209-225537-agent-architecture-m30-r1

**My thoughts:**

Written words and aspects seem more clear now, with a direct c2a on many questions that need one, what is still missing however is a visual review agent to ensure quality within how charts and artifacts are made in the lessons, right now there are still some visual artifacting and other related issues.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-visual-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: the thoughts named a visual review agent as what the lessons still lack, and the annotated figure in `reviews/image.png` shows the two failures it must catch, a connector label colliding with its arrow and a diagram that lists its parts without carrying a point, so the teach loop now runs a visual pass after the fact-check pass and records its findings beside the fact-checker's.

### Round 3

**Run:** bench/runs/_live/20261210-001703-agent-architecture-m30-r1, a quiz-only run

**My thoughts:**

The visual pass did help, the teach-only run bench/runs/_live/20261209-235552-agent-architecture-m30-r1 records 13 findings on its first pass (F2 is the connector label crossing its arrow, the thing I marked up in reviews/image.png) and 8 more on the second, so the figures are now the strongest part of what this tutor makes. What has no review at all now is the quiz. The quiz-only run bench/runs/_live/20261210-001703-agent-architecture-m30-r1 scores fine, key agreement 1.00 and neither solver flags an ambiguous item, and that is exactly the problem: the bench only checks that two solvers agree with the key, not whether an item tests anything at all.

q1 spends three sentences on Design X and Design Y before "Which difference makes Y an agent and X a workflow?" arrives, which is the same buried question I marked down in c1. q4's right answer is (d) "always these three steps in this order", which is the stem's own phrase "fixed workflow" wearing a different hat, so a student who never read the lesson can still pick it. And q3, q5 and q6 are the same rule, can the steps be fixed in advance, three times over, so O4's first half "tell workflows and agents apart by who owns the control flow" is carried by q1 and q2 alone while the second half gets four items.

I want a reviewer for the quiz as a subagent, that answers the quiz itself before it is allowed to read the key, and reports the items where a second option is also defensible, the options that can be recognised from their shape instead of from the material, the stems whose question arrives in the last sentence, and which items are repeating a rule another item already tested.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: the thoughts found the quiz the one job left with no review, with q4's right answer recognisable from its own wording, q1's question arriving in its last sentence and q3, q5 and q6 repeating a single rule; the quiz job now drafts to drafts/, has the quiz-reviewer answer the draft blind before it reads the key, revises at most two passes, and then writes the quiz, its key and `review-records/NNNN-quiz.md` once.

### Round 4

**Run:** bench/runs/_live/20261210-001942-agent-architecture-m30-r1, a quiz-only run

**My thoughts:**

The quiz reviewer earned its place, and it caught things the bench cannot see. Its first pass returned 11 findings, and the two that matter are Q1, "correct option restated the stem near-verbatim", which is the spot-the-difference problem I scored 3 on in c1, and Q4 of pass 2, that q1's correct option (c) pre-stated the "known in advance" criterion that q3 then asks the learner to produce itself, so the MCQ hands away the free response's answer. The final quiz is visibly better built, q1 now describes only what the two designs did and its right option makes the learner supply the link. It also caught a contract error no checker in the bench looks at, an empty `distractors` object on a numeric entry.

The price is real though, 964.6k tokens and 8.6 minutes against 329.1k and 2.5 for the same job with no reviewer, almost three times, and the loop never converged, it hit the two-pass cap with 7 findings still open, so I am keeping the cap at two and watching what the full run's quiz actually looks like.

What still has no review is the feedback on graded answers. grade writes verdicts and feedback in one pass, which is why "Explains enough" got a 2 in my c1 review, "too verbose in areas that don't matter, and too little in areas that do". I want a reviewer for that as a subagent too, reading a draft grade against the key, the submission and PREFERENCES.md, and reporting item by item what this learner would actually take away from the words they are given.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/feedback-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: the thoughts named the grade job as the last one with no review, after the quiz loop proved a reviewer catches what the bench cannot; grading now drafts to drafts/, has the feedback-reviewer check every item's verdict and feedback against the key, the response and `PREFERENCES.md`, revises at most two passes, and then writes the grade file and `review-records/NNNN-grade.md` once.
- Kind: modified skill
- Files: tutor/.claude/skills/quiz/SKILL.md, tutor/.claude/skills/grade/SKILL.md, tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/agents/feedback-reviewer.md
- Why: the step's first two runs had the quiz scenario hit its 15-minute wall-clock limit, once at `--jobs 3` and once at `--jobs 2`, with the quiz still in `drafts/`, so a second pass now needs a change of substance, an answer, an option's meaning, a verdict or a stated fact, rather than a rewording, and both reviewers are told the scenario has a clock and to answer each item once.

## Major review

**Run:** bench/runs/c2-review/20261210-022432-agent-architecture-m30-r1

**Live tries:**

bench/runs/_live/20261209-235552-agent-architecture-m30-r1, the teach-only run whose lesson and review records I rated, and
bench/runs/_live/20261210-022407-agent-architecture-m30-r1, where the same job with the planner wrote 4608 words and still ran out of clock

### Lesson

#### Technical correctness and facts

Rating: 4

The lesson I can rate from this step is the one in the live teach-only run, because teach in the scored run ran past its 45 minutes and left `RESOURCES.md` and a draft. Its fact-check record has 10 findings on the first pass and 5 on the second, an analogy that taught a false mechanism among them, and every factual claim in the page carries the source the plan named, which is what my c1 review said was missing. Not a 5, because a lesson that never gets written down has no facts in it either.

#### Pedagogy

Rating: 3

Retrieval practice in every section, feedback that says what a wrong answer is confusing instead of restating the right answer, and figures whose captions state a point rather than list their parts, the visual reviewer's record has 13 findings then 8, two declined with the reason written down. Held at 3 because that page is 3442 words, an estimated 22.95 minutes of the 30 that were asked for, so a learner working through it runs out of lesson before they run out of time.

#### Alignment with the learning goal

Rating: 4

Objective O3's facts are all covered, the win is written in Riley's words out of `MISSION.md`, and the makerspace thread runs through the examples instead of sitting on top of them. The horn and DevOps analogies are the ones `PREFERENCES.md` asks for, and the exception is named wherever there is a rule, which Round 3 of c1-skills was supposed to do and now holds.

#### Overall quality

Rating: 4

The best thing this tutor has made, and the loop records are the reason I believe it. The score is capped by the run rather than by the page: teach timed out, so this step has no committed lesson at all, and the length miss is still sitting in front of me.

### Quiz

#### Difficulty

Rating: 4

q3 asks for a count the design cannot overshoot out of test runs of 4, 9 and 14 calls, so the learner has to choose the worst case instead of just dividing, and the review record shows the key's tolerance going from 1 to 0.5 because 62 was the very overshoot error the item exists to catch. Not a 5, because q4 still has three options carrying their own disqualifier, which is the finding the loop declined and wrote down instead of fixing.

#### Coverage of the lesson's core

Rating: 4

Six items across the whole of O4, who owns the control flow, when a fixed workflow is the better choice, what an agent costs in calls, and the point where a tool result stops deciding the next step. q6 used to be answerable from q1's options, which the reviewer caught, and it is now an application item on a new scenario, a student being talked through the shop.

#### Wording and possible misreadings

Rating: 4

Every stem I could read supports one reading, after the reviewer made me cut the clause in q2 that handed over both the deciding fact and the criterion, and q5's options are all the same claim-and-consequence shape now, so the right answer is not findable by tone or by length. This is the criterion my c1 review rated a 2.

#### Writing quality

Rating: 4

The items name their scenario in the first sentence instead of arriving at it in the last, and the key's rationales say what each distractor is confusing, with three new misconception ids, M11 to M13, added because the reviewer refused to map an option onto an id that meant something else in `keys/0001.json`. 23 findings across two passes went into this file, and the two passes are the cap, not the whole job, so it is not a 5.

#### Alignment with the learning goal

Rating: 4

The whole quiz is on O4 and every wrong option is tied to a named misconception, which is the thing the grade job needs further down the line. It stops at 4 because two of the items still test the same rule about who decides the next step.

### Feedback

#### Useful

Rating: 4

The feedback tells the learner what their own answer got right and what to do next, in their world, q2's says the model writes a request naming the tool and that the program is what opens the calendar, and q4's leaves the counting to Riley instead of doing it for them, which is the single finding the feedback-reviewer raised against `PREFERENCES.md` and I applied. All six verdicts were re-checked against the key and confirmed, and the run scores verdict agreement 1.00 and false-wrong 0.00 against the topic's true grades.

#### Explains enough

Rating: 4

Enough of the mechanism to act on, and the misconception named in plain words, "the belief that the model runs the tools itself", which is what the 2 for this criterion in c1-skills was about. The one finding the reviewer raised was that q4's feedback handed the learner the count they were supposed to work out, and the rewrite leaves the counting as the action.

#### Personalized to how I like things explained

Rating: 4

The examples are the makerspace and the Friday laser-cutter trace Riley actually has, the length is short because `PREFERENCES.md` asks for short, and the next step is something they can do before the next lesson rather than a topic to reread. It stops at 4 because the workspace's own id turns up in the learner's sentence, "shows M4", which is bookkeeping that has no business in prose written for a person, and that is a one-line fix for final.

### Compared with the previous step

c1-skills rated Lesson 4/2/4/4 and Quiz 2/3/2/2/3 and Feedback 4/2/3, and its major review said the next step had to fix "Specificity, Intentionality and a concern for truth in how lessons are constructed and designed". The reviewers did that for the jobs they cover. Quiz moved from three 2s to 4s on the strength of 23 findings across two passes, one of which found a numeric item whose tolerance accepted the very error the item exists to catch, which no solver and no judge noticed. The fact and visual passes produced a lesson page whose claims are cited and whose figures make a point, and Feedback's "Explains enough" went from 2 to 4.

What did not improve is the one thing a reviewer cannot see, the clock. Teach timed out at 45 minutes and 6.44M tokens, and the run's total is 9.58M tokens and 64.7 minutes against c1-skills' 4.32M and 51.9. Since c1-skills was measured before the local engine cutover only today's own pairs are comparable, and the honest one is quiz, 329.1k tokens and 2.5 minutes with no reviewer against 1.36M and 8.9 with one. The bench numbers that could move did, key agreement 1.00, verdict agreement 1.00, misconception hit 1.00, 0 leaks, tutor expected behavior met 0.80 with one probe's judge call failing to return JSON, which is a scoring miss and not a tutor miss.

### What the next step should fix

Finish the teach job inside its own clock. The plan is right, the draft is right, and having both of them inside the main conversation's context is what spent 45 minutes and 6.44M tokens without ever starting a review pass, so c3-split hands the writing to its own subagent and puts a turn cap on the reviewers. What I will look for in c3-split's lesson is a page that is on length, has its review records, and is actually committed in the run folder, because the length is the criterion I have rated down in every step so far.
