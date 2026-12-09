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

### Round 3

**Run:** bench/runs/_live/20261207-003614-agent-architecture-m30-r1, a teach-only quick run

**My thoughts:**

The visual style is cleaner with an easier to follow lecture style than the first iteration. However the AI-Like tone is still present and obvious. Section headers start with overly bombastic single sentence punchy articles Ex: "A fuller window is not a better window"

This is important because it fails to capture important nuance when this kind of "advertisement writing" is utilized in an educational context. While it is true in most cases that a fuller windows is in fact not a better window and should be avoided, there are cases when filling a context window may be necessary for larger codebases and completely writing off filling up a context window for recall may result in degraded performance due to continual compaction, rather than just context rot and recall degrade. A large Language model that has a large context window and fills it up, depending on the situation, may outperform another model who just compacted to keep their context window small. That being said, this is highly situational, and the broad advice the model gives still stands (and is correct), and you should clear and start new sessions often and this style also helps avoid confusion in terms of what is "often the best" but there should be an explicit call out to when there are specific exceptions and provide an example of those instances.

Another instance of this is shown here "Between sessions: nothing is kept unless your program keeps it" The main problem here is "your program" between sessions an API provider may keep information, a better way to word this is the fact that the "permanent weights" of a large language model cannot be altered during inference, and the context window in which a model operates functions like "working memory" (like short-term memory).

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/SKILL.md
- Why: The thoughts found the visual style cleaner but the AI-like tone still obvious in bombastic advertising-style section headings that flatten nuance and hide exceptions and edge cases; the writing-style rules now require descriptive headings, explicit exception callouts with concrete examples, and precise mechanism language instead of absolutes about what other parties do.

### Round 4

**Run:** bench/runs/_live/20261209-032609-agent-architecture-m30-r1, a teach-only quick run

**My thoughts:**

This round is notably better, it reads closer to an actually professionally written learners textbook rather than a product pitch. The only remaining issues lie in some UI cleanup, (some boxes overlap with text in some rare instances)

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/references/LESSONS.md
- Why: The thoughts, with a screenshot, found figure boxes overlapping their text, and in the run's Figure 2 the 150-unit middle boxes are no wider than their longest lines, so the figure guide now sizes every box to its longest line with padding and the finish checklist verifies no text crosses a border.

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
