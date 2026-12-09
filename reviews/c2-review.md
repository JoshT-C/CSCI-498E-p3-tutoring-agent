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

## Major review

**Run:** bench/runs/c2-review/TODO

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
