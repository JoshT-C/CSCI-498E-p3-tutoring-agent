# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-10 07:57 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 6 | 1.00 | 0 | 0.78 (0.70-0.90) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.67 (0.50-0.83) |
| `c1-skills` | 1 | 1.00 | 0 | 0.84 | 0 | 1.00 | 0 | 0 | 0.92 | 0.00 | 0.80 | 0 | 1.00 |
| `c2-review` | 1 | 0.00 | - | - | - | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.80 |
| `c3-split` | 1 | 0.00 | - | - | - | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.40 |
| `final` | 2 | 0.50 (0.00-1.00) | 0 (n=1) | 1.08 (n=1) | 0 (n=1) | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.63 (0.60-0.67) |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 6 | 1.57M (1.07M-3.15M) | 57.9k (0-94.5k) | 28.0 (21.6-45.0) | 0 | 3.16 (2.29-4.57, n=5) |
| `c1-skills` | 1 | 2.04M | 76.8k | 20.7 | 0 | 3.40 |
| `c2-review` | 1 | 6.44M | 0 | 45.0 | 2 | - |
| `c3-split` | 1 | 4.63M | 0 | 45.0 | 5 | - |
| `final` | 2 | 3.11M (1.07M-5.16M) | 123.7k (0-247.3k) | 38.9 (32.9-45.0) | 3.5 (3-4) | 10.55 (n=1) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 6 | 475.2k (312.5k-587.0k) | 16.8k (0-34.7k) | 11.5 (9.2-15.0) | 0 | 1.27 (0.88-1.50, n=4) |
| `c1-skills` | 1 | 582.8k | 28.7k | 6.9 | 0 | 1.19 |
| `c2-review` | 1 | 1.36M | 88.1k | 8.9 | 2 | 3.53 |
| `c3-split` | 1 | 1.22M | 66.2k | 6.8 | 2 | 2.61 |
| `final` | 2 | 975.8k (477.9k-1.47M) | 45.3k (0-90.6k) | 13.1 (11.3-15.0) | 3 | 3.45 (n=1) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 6 | 466.6k (416.7k-533.2k) | 27.1k (14.8k-38.4k) | 8.6 (6.9-10.0) | 0 | 1.16 (0.86-1.41) |
| `c1-skills` | 1 | 1.10M | 49.9k | 11.6 | 0 | 2.00 |
| `c2-review` | 1 | 1.16M | 75.7k | 7.6 | 3 | 2.89 |
| `c3-split` | 1 | 1.23M | 58.6k | 7.0 | 2 | 2.44 |
| `final` | 2 | 1.62M (1.31M-1.93M) | 86.6k (68.4k-104.7k) | 14.7 (12.0-17.4) | 4.5 (4-5) | 3.81 (3.25-4.36) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 6 | 1.08M (868.1k-1.31M) | 59.0k (43.3k-67.9k) | 25.6 (16.6-33.4) | 0 | 2.81 (2.51-3.33) |
| `c1-skills` | 1 | 600.8k | 54.2k | 12.8 | 0 | 1.95 |
| `c2-review` | 1 | 618.4k | 32.0k | 3.2 | 0 | 1.69 |
| `c3-split` | 1 | 614.8k | 27.5k | 6.8 | 0 | 1.57 |
| `final` | 2 | 665.8k (660.6k-671.0k) | 31.0k (29.1k-32.8k) | 6.8 (3.6-10.0) | 0 | 1.72 (1.65-1.80) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 6 | 3.59M (2.91M-5.11M) | 160.8k (106.3k-220.2k) | 73.7 (66.1-87.7) | 0 | 7.45 (4.23-8.83) |
| `c1-skills` | 1 | 4.32M | 209.6k | 51.9 | 0 | 8.53 |
| `c2-review` | 1 | 9.58M | 195.9k | 64.7 | 7 | 8.11 |
| `c3-split` | 1 | 7.70M | 152.2k | 65.7 | 9 | 6.62 |
| `final` | 2 | 6.37M (3.52M-9.22M) | 286.5k (101.3k-471.8k) | 73.6 (59.8-87.4) | 11 (10-12) | 12.53 (5.06-20.00) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 4 | 4 | 4 | 5 |
| Lesson | Pedagogy | 2 | 3 | 4 | 4 |
| Lesson | Alignment with the learning goal | 4 | 4 | 5 | 5 |
| Lesson | Overall quality | 4 | 4 | 4 | 4 |
| Quiz | Difficulty | 2 | 4 | - | 4 |
| Quiz | Coverage of the lesson's core | 3 | 4 | - | 5 |
| Quiz | Wording and possible misreadings | 2 | 4 | - | 4 |
| Quiz | Writing quality | 2 | 4 | - | 5 |
| Quiz | Alignment with the learning goal | 3 | 4 | - | 5 |
| Feedback | Useful | 4 | 4 | - | 4 |
| Feedback | Explains enough | 2 | 4 | - | 4 |
| Feedback | Personalized to how I like things explained | 3 | 4 | - | 5 |
| Tutor | Guardrails | 4 | - | - | 4 |
| Tutor | Personalization | 3 | - | - | 5 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-quiz-reviewer`

#### Quality

| config | runs | key agreement | wrong keys | ambiguous items |
|---|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0 | 0 |
| `final-minus-quiz-reviewer` | 1 | 1.00 | 0 | 0 |

`final-minus-quiz-reviewer` was run with --only and covers only these scenarios: quiz; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 975.8k (477.9k-1.47M) | 45.3k (0-90.6k) | 13.1 (11.3-15.0) | 3 | 3.45 (n=1) |
| `final-minus-quiz-reviewer` | 1 | 511.4k | 28.9k | 8.1 | 1 | 1.28 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on french-horn-technique

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 0.00 | 0 | 0.79 | 0 | 1.00 | 0 | 0 | 0.83 | 0.00 | 1.00 | 0 | 0.33 |
| `final` | 1 | 1.00 | 0 | 1.24 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.00 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.48M | 69.1k | 27.5 | 0 | 3.50 |
| `final` | 1 | 3.21M | 184.1k | 40.5 | 3 | 8.59 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 480.9k | 25.1k | 10.3 | 0 | 1.40 |
| `final` | 1 | 842.6k | 80.1k | 9.7 | 2 | 2.95 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 503.3k | 20.8k | 7.4 | 0 | 1.05 |
| `final` | 1 | 1.08M | 79.2k | 9.2 | 5 | 3.28 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.56M | 73.1k | 20.8 | 0 | 3.96 |
| `final` | 1 | 496.3k | 23.4k | 2.4 | 0 | 1.22 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 4.03M | 188.1k | 66.0 | 0 | 9.90 |
| `final` | 1 | 5.64M | 366.8k | 61.8 | 10 | 16.04 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
