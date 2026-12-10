# Video script, P3 (about 8 minutes)

Screen cues are in [brackets]. Numbers are all from the runs in this repo, so I can stop and point at them.

---

## 1. What I built [show `tutor/.claude/`, then `configs/final/`]

My tutor runs entirely inside Claude Code. It does four jobs, teach, tutor, quiz and grade, and everything that makes it good at them is a file in this repo: four skills, five subagents, and one hook in `.claude/settings.json`. Nothing about it is code I wrote, which is exactly why I needed the bench, because the only way to tell whether a sentence in a skill or a whole subagent is worth anything is to run the same ten scenarios on the config with it and the config without it.

[open `tutor/.claude/skills/teach/SKILL.md` and scroll to steps 3 to 6]

The teach job is the interesting one. Step 3 starts a `lesson-planner` subagent that writes a plan with a source column. Step 4 starts a `lesson-writer` that reads that plan and writes the page into `drafts/` in its own context, so the fifty thousand words of research never ride along in the main conversation. Step 5 is me checking the draft once against the plan's source column. Step 6 writes the reviewed draft into `lessons/` in place instead of retyping it. The other three jobs are smaller: quiz drafts into `drafts/`, runs a `quiz-reviewer` for up to two passes and then writes the quiz and its key once; grade runs in a `grader` subagent, and the reason it has to is that hook.

[open `tutor/.claude/hooks/keys_guard.py` and the guard block in a trace]

That hook blocks any Read, Grep, Glob or Bash call that names `keys/` unless the call comes from `grader` or `feedback-reviewer`, so the answer key never enters the main conversation. In a live probe I watched it work, the main conversation ran `ls` over `keys/` and got `PreToolUse:Bash hook error: keys_guard: keys/ is off limits in the tutor's main conversation, so this call is blocked`, and the grade still came back at verdict agreement 1.00.

## 2. One review that changed the tutor [show `reviews/c2-review.md`, then `reviews/c3-split.md`]

In `c2-review` I added a fact-checking reviewer to teach. My round notes were happy with it, the findings were real, twenty three of them, and it fixed claims I would have shipped. Then I looked at the run. Teach went from 2.04 million tokens and 20.7 minutes to 6.44 million and a 45 minute timeout, and the page never appeared, it stayed in `drafts/`. The next two steps were me paying for that reviewer in wall clock, five teach timeouts in a row across two configs, and the length ratio dropped from 0.84 to 0.765 while the tokens tripled. In `c3-split` I took one reviewer out and moved the writing into its own subagent. In `final` I took both out and wrote the draft out in place. That is the review-to-change story this project is asking for, and it is not the answer I expected, because the reviewer I removed was finding real errors and it still was not worth it.

## 3. The blind comparison and the cost tables [show `p3 compare --reveal` output for grade, then the report's cost table]

Four blind sessions against the baseline, twenty pairs, teach, quiz, grade and tutor. I picked the `final` config on 14, the baseline on 4, and tied on 3. The one I trust is grade, twelve pairs, 9 to 2 for `final`, and I answered "could you tell which config made which" no on all twelve, so there was no style tell for me to hang the pick on, it was the content, the reply that used my own submission history and the one that refused to call an item settled when my reasoning still contradicted it. Teach and quiz I called immediately, so those two wins are real but easier to explain away. Tutor came out 3 to 2 with a tie, which agrees with my open reviews, the baseline's tutor replies were already its strongest job.

Then the cost side, which is the part that argues with the picks. The reveal's table says `final` cost 4.7 times the tokens on teach, 3.2 times on quiz and 3.9 times on grade. On tutor it cost 0.5 times the tokens and 0.1 times the minutes of the baseline, and its replies were still the ones I picked. The four skills are instructions about what to leave out, so they made the tutor cheaper and better at the same time, and the review loops are instructions about what to look at twice, so they made everything else more expensive.

What I am not allowed to claim off this. Key agreement is 1.00 with the quiz reviewer and without it, and 0 ambiguous items both ways, so the bench cannot see item quality at all, I only know the reviewer was worth it because I read its record, twelve findings and then nine, including two items whose right answer was guessable from the way the stem was written. My behavior-met numbers went 0.80 and 0.40 in two runs where the judge's call returned no JSON object, and that counts as behavior not met, so part of that dip is the measuring stick. And my twenty picks are one learner, me, on one topic, and on teach and quiz I could tell which side was which, so those picks are taste as much as evidence.

## 4. What my real session taught me that the bench could not [show `reviews/final.md`, Learning sessions]

I ran the tutor on my own instrument, French horn technique, thirty minutes of warm-up before a Thursday lesson. It corrected the premise before anything else, that pressing the mouthpiece into the lips does not make them buzz faster, it pinches them, it named the trap I would have fallen into, the huge breath before the hard notes, it said where its own analogy stops, a hose can close as far as it likes and lips have to stay open enough to vibrate, and it gave me a 5-5-5-5-5 plan with a test in the middle, slide the mouthpiece a few millimetres off on the top note, if the note survives the air was doing the work. It wrote to NOTES.md and wrote no learning record, which is its rule working, and that is the finding the bench will never give me, the record step should also fire when the tutor hands over a practice plan, because that plan is the thing I will want in front of me on Thursday.

## 5. The challenge and where I overruled the agent

The challenge was teach's clock and it was partly my own doing. My first runs used `--jobs 3` and then `--jobs 2`, and the quiz, which has a fifteen minute limit, started timing out too, so a third of my measurements were my own concurrency breaking them, not the tutor. I had to run everything at one job at a time, which is slower but is the only number I can defend. Then the real fix, and I had to overrule the direction the agent kept pushing, which was another reviewer: I capped the quiz reviewer at two passes and made a second pass have to be earned, I dropped both teach reviewers, and I changed step 6 so the reviewed page is written out in place instead of being recomposed. The next run finished teach at 32.9 minutes, 5013 words, length ratio 1.077, four figures, zero dead links and facts 1.00, with eight wrong claims caught and fixed before the page was placed.

I also overruled the project on cost, every run in this repo is on a local model at one job at a time rather than four, because I would rather have one honest slow set of numbers than a fast set where the limits bite.

## 6. The stretch, the same grader outside Claude Code [show `sdk/agent_sdk_grader.py`, then `sdk/comparison.json`]

The stretch is option 5, `agent-sdk-grader`, the grade job ported to the Claude Agent SDK. Same procedure, the `grade` skill as the system prompt, `grader` and `feedback-reviewer` as agent definitions, `keys_guard.py` armed again as an SDK hook with its own block message read out of the original file, a workspace staged the way the bench stages one, cost summed the way `p3` sums it. Then it graded the same two horn submissions the tutor had already graded. The one number is verdict agreement, 0.917 against 1.000, eleven of twelve items, for 1.21 million tokens in 11.5 minutes against 1.08 million in 9.2. It also started the same components in the same shape, a grader plus two reviewer passes on s1 and a grader plus one on s2, and ran 32 and 23 turns where the bench logged 32 and 22, so it reproduces the trajectory and not just the file format. Its one miss is item q5 on submission s2, which is the item the baseline missed as well, and the second pass I ran on s1 matched the tutor on all six items too, so the whole disagreement is one item out of twenty-four, a match rather than a measurement. It does say the grade job's quality is not Claude Code's loop giving me something for free.

[optional, second terminal window] This second window is the same tutor against a second model server on its own Claude Code profile, `claude-qwen`, eight slots. The honest note about it, it answers and it holds a conversation, but on a bench scenario it spent 796 thousand tokens and never wrote the quiz inside the fifteen minute limit, so every number in this repo comes from one engine, one job at a time.

## 7. Close

What I would do next is the smallest thing that could still work, one fact pass capped at about ten turns that reads the plan's source column and nothing else, a rule in the tutor skill about staying at my level when I ask it to derive something, which is the probe every config lost, and making the learning record fire when the tutor hands over a plan. The one item on that list that is no longer on it is the Agent SDK grader, which is in `sdk/` now, and the number I just gave, 0.917 against 1.000 at 1.1 times the tokens, is what I would put in front of anyone who asks whether any of this is Claude Code's doing rather than the tutor's.
