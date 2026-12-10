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

**Run:** bench/runs/c3-split/TODO

**Live tries:**

TODO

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

### Compared with the previous step

TODO

### What the next step should fix

TODO
