# Task format

One JSON file per task in `tasks/`. Generated from real issue records in the central register (`portfolio/issue-register/`); the generator is not part of the run path.

## Schema

```json
{
  "id": "rs-env-test-infra",
  "repo": "rescue-scanner",
  "repo_path": "rescue-scanner",
  "failing_revision": "e36f9a3",
  "fix_commit": "eb91285",
  "statement": "The scanner flags env keys used only by test infrastructure...",
  "runtime": "python",
  "issue_id": "2026-11-19-env-misconfig-test-infra-fp",
  "hidden_test": {
    "setup": {"fp-app/.env.example": "...", "check.py": "..."},
    "cmd": ["python", "check.py"]
  }
}
```

| Field | Rule |
|---|---|
| `id` | Unique, `<repo>-<slug>` convention. |
| `repo` / `repo_path` | Source repo name and its path relative to the portfolio root (`fix-bench/../<repo_path>`). |
| `failing_revision` | A committed revision where the bug exists. Never a range, never `null`. |
| `fix_commit` | The commit (or range end) whose delta fixes the bug. |
| `statement` | What a solver is told. Describes the symptom, never the patch. Must not contain the fix sha or the diff. |
| `runtime` | What the hidden test needs beyond Python (`node`, `python`, …). |
| `issue_id` | The register record the task was built from. |
| `hidden_test.setup` | Map of path → file content written into the failing checkout before the test runs. |
| `hidden_test.cmd` | Command run inside the worktree. Non-zero = the bug still reproduces. |

## Admission rules

A task is admitted only if all of these hold — `tests/test_fix_bench.py` enforces most of them:

1. The register record for `issue_id` exists, is `status: fixed` and `publishable: true`, and names a committed `failing_revision` and `fix_commit`.
2. `run <task>` reports `baseline_fail: true` and `patched_pass: true` — the hidden test actually distinguishes the two revisions.
3. The hidden test is re-run before admission; a flaky result disqualifies the task until fixed.
4. The statement does not leak the fix (loader guard + a test asserting no sha/diff in the statement).
5. The checkout is a detached worktree at the failing revision — no fix commit in the visible history.

## Writing a hidden test

- It must decide pass/fail on behaviour, not on the presence of a file. Scan the app, run the check, assert the outcome.
- Keep it dependency-free where possible (stdlib `check.py`, a fixture app under `setup`). If the task needs the repo's real dependencies, create a venv inside the check and install the repo's own requirements (`da-verification-count-drift` does this).
- Print the evidence before exiting non-zero; the runner keeps the last 2 000 characters of output.
