# Fix Bench

**Real bug-fix tasks scored by hidden regression tests, so an agent cannot pass by guessing.**

Most coding benchmarks can be gamed by pattern-matching the visible test. Fix Bench scores against tests the agent never sees, and records the diff it produced.

[**Live demo**](https://fishraposo.github.io/fix-bench/)

## What you get

- Hidden regression tests as the only score
- Per-task record: prompt, diff, result, failure reason
- Runs a single task or a whole suite
- Deterministic and offline

---
A small benchmark of **real** bug-fix tasks, scored deterministically. Every task is a defect that was actually found, registered and fixed in one of the sibling portfolio repos — the task pins the failing revision, a fix commit, and a hidden test that fails before the fix and passes after it. Nothing is staged or invented.

![Fix Bench — recorded run](docs/images/portfolio/cover.png)

**Recorded run:** `runs/2026-11-19-reference.json` — 6 tasks, 3 repos, all reproduced (hidden test failed at the failing revision, passed after the fix-range patch). Static page: `site/index.html` after `python scripts/build_page.py`.

## 30 seconds

```bash
python -m fix_bench list        # the task inventory
```

Six tasks across `rescue-scanner`, `deploy-doctor` and `docs-answer`, each with its source issue id, failing revision and fix commit.

## 2 minutes

```bash
python -m fix_bench run rs-env-test-infra     # checkout failing rev, hidden test, patch, re-test
python -m fix_bench replay runs/2026-11-19-reference.json   # re-score the recorded run
```

`run` checks out the failing revision in a temporary git worktree, writes the hidden-test fixture, runs the check (must fail), applies the reference patch, runs it again (must pass). `replay` re-executes the recorded run and compares verdicts — deterministic, offline, no model.

Requires the sibling repos (`../rescue-scanner`, `../deploy-doctor`, `../docs-answer`) to be checked out next to this repo. Python 3.11+ and git only; `da-verification-count-drift` additionally creates a local venv to install the repo's own requirements.

## 30 minutes

- `docs/TASK_FORMAT.md` — the task JSON schema and the admission rules.
- `docs/SCORING.md` — how a submission is scored and what a recorded run is.
- `docs/RESULTS.md` — the dated results table (sample-size warnings included).
- `docs/ARCHITECTURE.md` — worktree isolation, patch application, replay.
- `tests/` — format validation, inventory rules, and a real end-to-end task run.

## What it is not

Six tasks is a **task set, not a leaderboard**. It says nothing general about which agent is better. A live agent run costs money and happens only when the owner approves it; the default path replays recorded runs.

## Part of the stack

[Client Portal](https://github.com/FishRaposo/client-portal) · [Docs Answer](https://github.com/FishRaposo/docs-answer) · [Deploy Doctor](https://github.com/FishRaposo/deploy-doctor) · [Rescue Scanner](https://github.com/FishRaposo/rescue-scanner) · [Triage Agent](https://github.com/FishRaposo/triage-agent)

Two flagships and four supporting pieces. Client Portal and Docs Answer carry the deepest work; Deploy Doctor reads the failed build, Rescue Scanner audits the generated app, and Triage Agent is the approval-gated workflow. Fix Bench exists because they each hit a real bug: every task here is one of those defects, with a hidden test that decides the score.
---

Built by [Vinícius Raposo](https://fishraposo.github.io) — more work, and contact for fixed-price engagements.
