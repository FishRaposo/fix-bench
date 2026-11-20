# Contributing

This is a personal portfolio piece. The most useful contribution is a task that
turns out not to be a real defect, or a task whose hidden test does not actually
decide pass or fail.

## Run it

```sh
python -m fix_bench list
python -m fix_bench replay runs/2026-11-19-reference.json
```

The sibling repos (`../rescue-scanner`, `../deploy-doctor`, `../docs-answer`) must
be checked out next to this repo. Python 3.11+ and git only.

## Before opening a pull request

```sh
python scripts/verify.py
```

## A new task must satisfy

- Its source is a real issue record with `status: "fixed"` and a fix commit.
- `python -m fix_bench run <task>` shows `baseline_fail: true` and
  `patched_pass: true` before it lands.
- The statement does not give the fix away.
- It is not a redesign — one bounded change.
- Recorded-run outputs are regenerated, not hand-edited.

## Conventions

- Conventional commit subjects (`fix:`, `feat:`, `docs:`, `test:`, `chore:`).
- Six tasks is a task set, not a leaderboard. Do not add a ranking claim.

## Reporting a security issue

Use [SECURITY.md](SECURITY.md), not a public issue.
