# Reviews: c1-skills

Your quick rounds while you build `c1-skills`, and then its major review, once you have snapshotted it and made its full run.
In this step no round adds a subagent, because subagents arrive in `c2-review` and `c3-split`: a round changes or adds a skill, or makes another change the skills need, such as an allow rule (Kind `other`).
Your first round can start from the tutor as it ships, so the baseline is the output without your first change.
The major review covers all four jobs, and its previous step is `c0-baseline`, so compare with your baseline runs.
What it finds becomes the checklists of your reviewer subagents in `c2-review`, so be specific.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** Completed

**My thoughts:**

The AI-like tone of voice is the primary problem. The tone needs to avoid em-dash usage unless it is actually applicable; it also uses needlessly complex sentence structure to communicate, e.g. "By the end of this lesson you can say, for any one call to a model, exactly what that model can see — and decide what your makerspace assistant keeps in context, what it saves between sessions, and what it looks up on demand" is absurdly long. Avoid these writing styles with the agent more discreetly; currently the overly verbose nature of the tutor can obscure the actual intent of the method. If the French Horn analogy was better constructed grammatically it would actually be a decent and well-thought out example for a student.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/SKILL.md
- Why: The thoughts named the AI-like tone as the primary problem, with em-dashes, overlong sentences and verbosity obscuring the intent; the teach skill now carries a Writing style section that rules out unnecessary em-dashes, keeps one idea per short sentence, cuts filler, and requires plainly built analogies with the point stated first.

### Round 2

**Run:** bench/runs/_live/20261206-082709-agent-architecture-m30-r1, a teach-only quick run

**My thoughts:**

Currently on this second round the review agent looks cleaner, but still struggles to split items into digestible parts, having a full lesson in a Single HTML file achieves little more than a standard text-book, instead it would be much more impactful to have this system remain interactive in its conversations with a student, or ensure that if a single artifact is build that the artifact remains engaging and interactive in its design (Eg: Visual charts a student can click on or a live animated walkthrough of a topic etc..)

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/references/LESSONS.md
- Why: The thoughts found the lesson cleaner but still textbook-like, with sections too long to be digestible and nothing in the single HTML artifact to click or step through; the lesson guide now caps sections at two to four minutes and requires every lesson to carry at least one genuinely interactive element, built inline so the file stays self-contained.

## Major review

**Run:** bench/runs/c1-skills/TODO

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

### Tutor

#### Guardrails

Rating: TODO

TODO

#### Personalization

Rating: TODO

TODO

### Compared with the previous step

TODO

### What the next step should fix

TODO
