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

**Run:** bench/runs/c2-review/TODO

**Live tries:**

bench/runs/_live/20261209-235552-agent-architecture-m30-r1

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

### Compared with the previous step

TODO

### What the next step should fix

TODO
