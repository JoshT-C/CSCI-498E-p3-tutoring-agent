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

**Run:** TODO

**My thoughts:**

TODO

**What changed:**

- Kind: TODO
- Files: TODO
- Why: TODO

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
