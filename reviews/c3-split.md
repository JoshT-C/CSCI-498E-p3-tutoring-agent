# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/_live/20261209-235552-agent-architecture-m30-r1, a teach-only run of the tutor as c2-review left it

**My thoughts:**

The two review loops are doing their job and I am not going to touch them, the record from this run shows 13 findings then 8 on the figures and 10 then 5 on the facts, and the lesson that came out of it is the best thing this tutor has made. What is still soft is the shape of the thing, this run's own score.json puts the lesson at 3442 words, an estimated 22.95 minutes against the 30 it was asked for, a length ratio of 0.765, and that is the same miss I wrote about in c1 and c2. The reason looks structural to me, teach plans, researches, writes and draws its figures inside one context, so the plan is improvised in the same pass that is already running out of room, and the word budgets get quietly dropped as the writing goes.

I want the planning to be its own role with a fresh context that has read the mission, the records and the lesson guides and hands on a section-by-section word budget before anyone writes a sentence, so that the writing has a budget to hit instead of inventing one, and so the reviewers get an artifact that was built to a plan rather than one that grew. This is also where I want the length study's number to come from later, a plan that says how many words each section is supposed to be is something I can check.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-planner.md, tutor/.claude/skills/teach/SKILL.md
- Why: the thoughts found the teach job planning, researching, writing and drawing in one context, with the length miss (0.765 of the requested 30 minutes in that run) coming from a plan improvised in the same pass that runs out of room; teach now starts the lesson-planner first, which reads the mission, the records and the resources and writes `drafts/plan-NNNN.md` with sections and a word budget per section, and the draft is written to that plan.

### Round 2

**Run:** bench/runs/_live/20261210-022407-agent-architecture-m30-r1, a teach-only run with the planner and no writer

**My thoughts:**

The planner fixed the length, which is the thing I have been rating badly since c1. The run before this one wrote 3442 words for a 30 minute lesson, a length ratio of 0.765, and this one wrote 4608 words, an estimated 30.7 minutes, because `drafts/plan-0001.md` came back with eleven sections, each with its own word budget, and the writing followed them. The plan is also the first thing in this tutor I can inspect before a word of prose exists: the win in the learner's words, the learning records it builds on named by id, which section carries which figure and what the figure's point is, the terms that have to be explained rather than assumed, and a "Left out" list that says the tokenizer and prompt caching are deliberately not in this lesson.
The scenario still timed out at 45 minutes, 6.44M tokens, no final lesson, and the reason is where the writing happened. The plan and then the 4600 word draft both went into the main conversation's own context, so every turn after the draft carried them both again, and the two review passes never got to run. So the writing goes to its own subagent, one that reads the plan, writes the draft and reports counts rather than prose, and the reviewers' turn caps come down from 30 and 25 to 14, because I want their findings and not their re-reading.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-writer.md, tutor/.claude/skills/teach/SKILL.md
- Why: the thoughts found the teach job spending its clock carrying 4600 words of its own draft in the main conversation's context, so teach now hands the plan to the lesson-writer, which writes `drafts/NNNN-<slug>.html` in a fresh context to the plan's budgets and reports its counts instead of its prose.
- Kind: other
- Files: tutor/.claude/agents/lesson-fact-checker.md, tutor/.claude/agents/lesson-visual-reviewer.md
- Why: the same run never reached the review passes at all, so both teach reviewers stop at 14 turns, which is enough to read the draft, check their own list and write the report, and leaves the scenario's clock for the loop that has to fit inside it.

## Major review

**Run:** bench/runs/c3-split/20261210-033054-agent-architecture-m30-r1

**Live tries:**

bench/runs/_live/20261210-022407-agent-architecture-m30-r1, the teach-only run with the planner and no writer, whose `drafts/plan-0001.md` is the artifact this round is about, and bench/runs/_live/20261209-235552-agent-architecture-m30-r1 for the c2 lesson I rated against it

### Lesson

#### Technical correctness and facts

Rating: 4

The page cites 36 sources and every section of `drafts/plan-0001.md` names the line in `RESOURCES.md` its claims come from, which is the mechanism the fact-checker used to supply in a second read. The fact check itself never ran in this run, the clock ran out first, so correctness here rests on the plan's source column and on my own reading of the two sections that carry mechanism claims, the resend between steps and the curation section that says more context is not better. Both match the Anthropic and Claude Code pages in `RESOURCES.md`, and the numeric claims are labelled as illustrative, so 4 and not 5.

#### Pedagogy

Rating: 4

The warm-up is two reveal-on-click recalls pointed at learning records 0001 and 0002 by id, there are 27 buttons in the page doing retrieval work, four figures each with a caption that states what to notice, and the practice feedback names the misconception it expects instead of restating the answer. It is a 4 and not a 5 because two `Check your answer` blocks in a 30 minute lesson is thin, the plan promised practice in more sections and the writer ran out of room for them.

#### Alignment with the learning goal

Rating: 5

The page names objective O3 in its header, puts the win in Riley's own words from `MISSION.md`, "what to keep in context, what to save between sessions, and how to find the right page", says which two sessions it builds on, and ends where the mission goes, the design review in five weeks. Nothing on the page is there because it is interesting rather than because O3 needs it, which is the thing the plan was built to enforce.

#### Overall quality

Rating: 4

4714 words, an estimated 31.43 minutes against the 30 asked for, a length ratio of 1.048, against 0.765 in the step before it. It is the best page this tutor has made and it is still a draft in `drafts/`, because teach spent its 45 minutes on the plan, the writing and the check and never got to place it in `lessons/`, so the score is capped by the run the same way the previous step's was.

### Compared with the previous step

c2-review rated Lesson 4/3/4/4 on a page that came in at 3442 words, 0.765 of the length, and said the next step had to finish teach inside its own clock. The split did the first half of that. The same job with a planner and a writer wrote 4714 words at a ratio of 1.048, the pedagogy rating moved from 3 to 4 because the interactivity is now planned rather than bolted on, and teach's cost fell from 6.44M tokens to 4.63M. It did not do the second half, teach timed out at 45 minutes again, and the run's lesson is a draft, which is the one thing the step promised.

The jobs the split did not touch stayed where they were, quiz 6.8 minutes and key agreement 1.00 against 8.9 minutes and 1.00 in the previous step, both grades 1.00 verdict agreement and 0.00 false-wrong, 0 leaks. Tutor expected behavior met fell to 0.40 from 0.80, and that is a scoring artifact, two of the eight scoring calls came back with "no JSON object in the reply" and a probe whose judge failed is scored as not met, so I am reading it as a bench miss rather than a tutor miss, which is the same kind of thing as my own reviewer loop counting a pass that never ran.

### What the next step should fix

Teach has to put the file where the learner can read it. `final` takes the two review passes out of the job entirely and makes the check one read of the draft against the plan's source column, on the rule I wrote in DECISIONS.md, that a component goes when its cost is the clock and its findings are the kind I can make myself in one read. What I will look for in `final`'s two runs is a lesson in `lessons/` at a length ratio near 1.0 with its review record beside it, and a teach scenario that finishes inside 30 minutes, because the split proved the plan and the writing are cheap enough and the passes are what is left. The other thing to fix is my own reading habit, the tutor probes need replies I can judge, and a scoring call that fails should not be counted as a tutor failing to answer.
