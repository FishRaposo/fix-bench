# AGENTS.md — Fix Bench

## What this repo is

A small benchmark of real bug-fix tasks that scores a coding agent. Each task is a real bug from the portfolio repos: the repo at the failing revision, a task statement, the hidden regression test that decides pass or fail, and a rubric.

Type: CLI (supporting; working name). Portfolio piece of Fish (Vinícius Raposo), Full-Stack & AI Engineer. Planned 2026-11-17; update this line when the first version exists.

## Read first

- `README.md` — what the piece does and the 30-second / 2-minute / 30-minute path.
- `docs/ARCHITECTURE.md` — runtime modes, data flow, the decision boundary.
- `docs/ISSUE_REGISTER.md` — the issue-register rule and record format (summarised below).
- `docs/NO_INFRA.md`, `docs/DEMO_CONTRACT.md`, `docs/CASE_STUDY.md`, `docs/verification.md`.
- `docs/TASK_FORMAT.md`, `docs/SCORING.md`, `docs/RESULTS.md` (dated score tables only).

## Register every issue you find

This is a standing instruction for every agent and person working in this repo. The records are the data for Fix Bench and for this repo's case study.

1. **When you find an issue, register it before you fix it.** An issue is any real defect: a flaky scorer, a task that leaks its answer, a run that does not reproduce its stored score, a task whose test passes without the fix; also any failed build or CI run, failing or flaky test, tool or review finding, security gap, or doc that caused a wrong action. Issues you caused yourself count.
2. **Write one file:** `docs/issues/<YYYY-MM-DD>-<short-slug>.json`, in the format in `docs/ISSUE_REGISTER.md`. Start with `"repo": "fix-bench"`, `"status": "open"`, the symptom, the exact commands that reproduce it, and `failing_revision` (commit the failing state first if it is not committed).
3. **Fix it with a regression test** that fails before the fix and passes after.
4. **Update the same file:** `fix_commit`, `regression_test`, `root_cause`, `"status": "fixed"`, and `bench_candidate` (`yes` only if a test decides pass or fail, the failing revision is committed, and the fix is one bounded change).
5. **Never delete a record** and never stage an issue to have one. A mistaken record is marked `not-a-bug` with the reason.
6. **No secrets, keys, personal data, client names or client code** in a record.
7. **Say it in your report:** every hand-back lists the issue ids you registered or updated, or says "no issues found".

The hub collects these files into its central register with `python scripts/collect_issues.py` (run from the hub root). This repo's file is the source; correct it here.

## Rules for this piece

- A task is built only from an issue record with `publishable: true`, a committed `failing_revision` and a `fix_commit`. The records come from the hub's central register (`portfolio/issue-register/`). No invented or staged task.
- A task never leaks its fix: the checkout has no fix commit in its history and the statement does not describe the patch.
- The default path replays recorded agent runs and re-scores them deterministically. A live agent run costs money and happens only when Fish approves it.
- A score is published only as a dated table: agent or model, date, number of tasks, pass count. With a handful of tasks it is not a ranking; say so next to every table.
- A hidden test is run repeatedly before a task is admitted; a flaky test disqualifies the task until fixed.

## Rules for every piece

- **Real, not staged.** No fake broken state, no synthetic rescue, no invented result. The case study names a real issue from `docs/issues/`.
- **No-infra local run.** Python 3.11+ and Node 24+ only: no Docker, WSL, database server, cloud account or key on the default path. Real adapters are optional and behind an explicit flag.
- **No claims.** Nothing in the repo says it has users, clients, payments or production use, and no metric appears without the dated run that produced it.
- **Run a real check before reporting done:** the repo's verification command, or the tests that exercise the change. A syntax check does not count. If a check could not run, say which and why.
- **Keep the docs current:** a change to behaviour updates the README, the affected `docs/` file and this file in the same change.
- **Owner-only actions:** pushing, opening the repo to the public, releases, Pages deploys, pins, spending money on a model or service, and any message or pull request outside this repo are Fish's. Commit locally; prepare the rest and name what is left for him.
- **English**, plain and factual.

## Commands

```bash
python -m fix_bench list                                  # task inventory
python -m fix_bench run <task-id> [patch]                 # baseline-fail + patched-pass check
python -m fix_bench replay runs/2026-11-19-reference.json # deterministic re-score
python -m unittest discover -s tests -v                   # unit suite
python scripts/verify.py                                  # verification command
python scripts/build_page.py                              # static recorded-run page -> site/
python scripts/cards.py                                   # render the three cards
```

Task runs need the sibling repos checked out next to this repo (`../rescue-scanner`, `../deploy-doctor`, `../docs-answer`). Python 3.11+ and git; no other install on the default path.
