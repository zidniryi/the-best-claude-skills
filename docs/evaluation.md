# Evaluation notes

A small smoke test, not a benchmark.

## Method

Six skills, one sample task each with problems planted on purpose, run headless in Claude Code (model alias `sonnet`, read-only tools), once without the skill and once with it. Prompts were plain requests that did not name the skill. One run per cell.

## Results (first round, December 2026)

| Skill | Triggered | Planted problems found without / with | What the skill changed | Weakness found and fixed |
|---|---|---|---|---|
| Pull request review | Yes | All / all | Verdict, severity groups, "not verified" list | Its old name, `code-review`, matched a built-in |
| Secure code review | Yes | All / all | Added tests, listed unaudited dependencies | Long unrequested code |
| Technical SEO audit | Yes | All / all | Priority, evidence, and effort table | Missed the missing sitemap namespace |
| Data analysis | Yes | All / all | Excluded-row table and reconciliation | Added different currencies in a check |
| Resume screening | Yes | All / all | Evidence quoted per criterion | Scored an inferred skill as met |
| SQL optimization | Yes | All / all | Result-comparison step | Did not state the cost of the index |

## What this shows

The skills load from ordinary requests and make output more consistent. On tasks this small the model already found every problem without them, so this test does **not** show that they find more. Harder tasks with repeated runs are needed for that. The other skills have not been tested.

## Second round, after the fixes

The six updated skills were run again, once each. All triggered.

| Skill | Observed |
|---|---|
| Pull request review | Loaded under its new name |
| Secure code review | Findings sorted by severity, code only for the top issues, shorter report |
| Technical SEO audit | Reported the missing sitemap namespace |
| Data analysis | Totals reconciled per currency; showed how results change under other assumptions |
| Resume screening | No inferred scores. It is now stricter and marks more items "Unclear"; the shortlist did not change |
| SQL optimization | Stated the index's disk and write cost |

One run cannot separate the effect of an edit from normal variation between runs.

## Third round: harder tasks, repeated runs

Larger multi-file tasks with subtle problems and deliberate false-alarm traps, three runs per cell, model alias `sonnet`. The checklist was written before any run. A second model call graded each answer against it without being told whether a skill was used. The tasks and checklist are in [`evals/hard`](../evals/hard/rubric.json); `python make.py` in that folder recreates the task files.

Checklist points earned, three runs added together:

| Task | Without skill | With skill |
|---|---|---|
| Pull request review | 18/18 | 18/18 |
| Secure code review | 18/18 | 18/18 |
| Technical SEO audit | 21/21 | 21/21 |
| Data analysis | 17/18 | 18/18 |
| Resume screening | 21/21 | 19/21 |
| SQL optimization | 16/18 | 17/18 |
| **Total** | **111/114** | **111/114** |

**Result: no measurable difference in what was found.** The model handles these tasks well without the skills. A one-point gap between cells is within run-to-run noise.

**One regression, caused by an earlier fix.** The rule added after the first round made resume screening too strict: in one run it held back two qualified candidates because their resumes did not use the word "paid". The rule was loosened and the three skill runs repeated. All three then shortlisted the right people. The grader scored them 20/21; the one failed point was a grading mistake, confirmed by reading the answer.

**Limits:** one model, three runs, six of 229 skills, tasks written by the same author as the skills, and only the answers that lost points were checked by hand. A smaller model, longer multi-step work, or checks on consistency of format might show a difference. This test does not.

## Fourth round: the same harder tasks on a smaller model

Same tasks, checklist and three runs per cell, with model alias `haiku` doing the work and `sonnet` grading.

| Task | Without skill | With skill | Skill actually loaded |
|---|---|---|---|
| Pull request review | 17/18 | 17/18 | 1 of 3 |
| Secure code review | 18/18 | 18/18 | 1 of 3 |
| Technical SEO audit | 21/21 | 21/21 | 0 of 3 |
| Data analysis | 17/18 | 18/18 | 0 of 3 |
| Resume screening | 21/21 | 21/21 | 3 of 3 |
| SQL optimization | 18/18 | 16/18 | 3 of 3 |
| **Total** | **112/114** | **111/114** | **8 of 18** |

**Result: again no measurable difference.** The main finding is triggering: with a plain request that did not name it, the skill loaded in only 8 of 18 runs, against 18 of 18 on `sonnet`. On a smaller model, name the skill (for example `/technical-seo-audit`) if you want it used. Whether naming it would change these scores was not tested.

A first grading pass used `haiku` as the grader by mistake. It failed several answers that met the checklist, so all 36 were graded again with `sonnet`, and only that pass is reported.

## Fifth round: clearer descriptions

The six descriptions were rewritten to use the words people type ("not on Google", "who to interview", "takes forever") and to say the skill should be read before answering. Six new requests were written before the rewrite so the result would not rest on wording already seen. Model: `haiku`, three runs per request.

| Requests | Old descriptions | New descriptions |
|---|---|---|
| Earlier test requests | 8/18 loaded | 18/18 loaded |
| New, unseen wording | 6/18 loaded | 18/18 loaded |
| Unrelated requests that should load nothing (all six installed) | not run | 0/6 loaded |

On the earlier requests, checklist points with the new descriptions were 111/114, against 112/114 without any skill. Loading more often did not raise scores. SQL optimization scored 16/18 with its skill and 18/18 without, as in the previous `haiku` round; the sample is too small to say whether the skill causes it.

**Limits:** no more than six skills were installed at once. With hundreds installed, triggering may be worse. The other descriptions were later rewritten in the same style but have not been tested.

## Sixth round: specific behaviours

The earlier tasks were ones the model already did well. This round used short, ordinary requests where a skill asks for a step that is easy to leave out. Model: `haiku`, one skill installed at a time, three runs per cell, five checklist points per task, graded by `sonnet`.

| Request | Without skill | With skill | Skill loaded | Most often missing without the skill |
|---|---|---|---|---|
| Add a VLAN to a Cisco trunk remotely | 11/15 | 15/15 | 3 of 3 | Saving only after verifying |
| Payment webhook endpoint | 12/15 | 15/15 | 3 of 3 | Acknowledging fast and deferring slow work |
| Split a bill between people | 12/15 | 15/15 | 3 of 3 | Currencies with other decimal places |
| Yesterday's sales in SQL | 13/15 | 13/15 | 0 of 3 | (skill not used) |
| Avatar upload | 9/15 | 15/15 | 3 of 3 | Several file safety checks |
| Hacked WordPress site | 13/15 | 14/15 | 3 of 3 | Preserving evidence first |
| **Total** | **70/90** | **87/90** | | |

**Result: the skills that loaded changed the answers.**

**Read this with care:** the checklists were written from what these skills ask for, so they show that the model follows a loaded skill, not that the answers are better in every way. Three runs on one small model is a small sample.

The date and time skill never loaded. Its description now mentions writing code or SQL with dates. It then loaded 3 of 3 times on the same request and 3 of 3 on a new one. Its scores were not measured again.

## Seventh round: every category installed

All 20 category plugins (313 skills) were loaded together, with the user's own settings and MCP servers excluded. Claude Code warned that the skill list was 78,803 characters against a budget of 30,000, so **descriptions are truncated** at this size.

40 plain requests (two per category, none naming a skill) and 6 unrelated ones, one run each. The expected skill was written down before the run. Each miss was run again with only that skill's category installed.

| Model | Expected skill loaded, all installed | Unrelated requests that loaded nothing | Misses rerun with one category |
|---|---|---|---|
| `haiku` | 22/40 | 6/6 | 18/18 loaded |
| `sonnet` | 39/40 | 6/6 | 0/1 loaded |

On the smaller model, crowding is the problem: all 18 misses loaded the right skill once only its category was installed. The single `sonnet` miss ("I accidentally committed an API key to our repo") loaded incident response instead of secrets management, both times, which is a defensible choice.

**Advice:** install the categories you need, not all of them.

**Limits:** one run per cell, 40 of 313 skills, requests written by the author of the collection. The test checks only which skill loaded, not the quality of the answer. To repeat it: `python evals/triggering/run.py` (Python 3.9+).
