# Components

One entry for every skill and every subagent you built, from `c1-skills` to `final`, including the ones you dropped, even one you took out again before any snapshot.
The heading is the skill's folder name or the subagent's `name` from its frontmatter, and `reviews/README.md` says what each field holds.
Replace the empty entry at the bottom with your first component, and copy it for each one after that.
Claude Code may fill in Kind, Step added, and With and without; Kept in final is yours, and with Kind it is all an entry needs.
Purpose and Review are yours too, and optional.

<!--
An example of a finished entry:

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: My c1 review found two quiz items that could be read two ways (q2 and q4) and one whose correct option repeated the stem; a reviewer with a fresh context reads the draft the way a learner will, which the quiz skill writing its own items cannot do, so it is a subagent and not a step in the skill.
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: Without it, q2 asked which design "is better" with no criterion; with it, every stem names its criterion and the reviewer's record shows two items flagged and fixed in one pass, for about 0.6M more tokens per quiz, which I think a quiz is worth, because a misread item teaches the wrong thing.
- Kept in final: yes
-->

### teach

- Kind: skill
- Step added: c1-skills
- With and without: reviews/c1-skills.md, Round 1 (without) and Round 2 (with) for the writing-style rewrite; Round 2 (without) and Round 3 (with) for the interactive-design rewrite; Round 3 (without) and Round 4 (with) for the descriptive-headings-and-exceptions rewrite; Round 4 (without) and Round 5 (with) for the figure text-fit fix
- Purpose: TODO
- Review: TODO
- Kept in final: TODO

### tutor

- Kind: skill
- Step added: c1-skills
- With and without: added as a batch in c1-skills with the quiz and grade skills, not one per round; without is the c0-baseline run, where teach routes all four jobs, and with is the c1-skills snapshot run, where this skill handles its own job
- Purpose: TODO
- Review: TODO
- Kept in final: TODO

### quiz

- Kind: skill
- Step added: c1-skills
- With and without: added as a batch in c1-skills with the tutor and grade skills, not one per round; without is the c0-baseline run, where teach routes all four jobs, and with is the c1-skills snapshot run, where this skill handles its own job
- Purpose: TODO
- Review: TODO
- Kept in final: TODO

### grade

- Kind: skill
- Step added: c1-skills
- With and without: added as a batch in c1-skills with the tutor and quiz skills, not one per round; without is the c0-baseline run, where teach routes all four jobs, and with is the c1-skills snapshot run, where this skill handles its own job
- Purpose: TODO
- Review: TODO
- Kept in final: TODO

### quality-audit

- Kind: skill
- Step added: c1-skills
- With and without: added as a batch in c1-skills with the tutor, quiz and grade skills; it is a fifth skill beyond the four the bench starts by name (598E needs at least five), it is topic-general, and the bench does not start it, so it has no with-and-without run of its own
- Purpose: TODO
- Review: TODO
- Kept in final: TODO

### lesson-fact-checker

- Kind: subagent
- Step added: c2-review
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Purpose: TODO
- Review: TODO
- Kept in final: TODO

### lesson-visual-reviewer

- Kind: subagent
- Step added: c2-review
- With and without: reviews/c2-review.md, Round 2 (without) and Round 3 (with)
- Purpose: TODO
- Review: TODO
- Kept in final: TODO

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- With and without: reviews/c2-review.md, Round 3 (without) and Round 4 (with)
- Purpose: TODO
- Review: TODO
- Kept in final: TODO

### feedback-reviewer

- Kind: subagent
- Step added: c2-review
- With and without: reviews/c2-review.md, Round 4 (without) and the live grade run bench/runs/_live/20261210-002905-agent-architecture-m30-r1 (with), since the step's full run is the first committed run that holds it
- Purpose: TODO
- Review: TODO
- Kept in final: TODO

### lesson-planner

- Kind: subagent
- Step added: c3-split
- With and without: reviews/c3-split.md, Round 1 (without) and Round 2 (with)
- Purpose: TODO
- Review: TODO
- Kept in final: TODO
