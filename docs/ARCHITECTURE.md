# Architecture — Fix Bench

## Pieces

- `fix_bench/tasks.py` — task dataclass + JSON loader. Validates required fields, the hidden-test shape, and the answer-leak guard (a statement must not name the fix).
- `fix_bench/runner.py` — the executor. `run_task()` does the full protocol in a temporary git worktree; `replay()` re-scores a recorded run.
- `fix_bench/__main__.py` — CLI: `list`, `run <task> [patch]`, `replay <run.json>`.
- `tasks/*.json` — the task set, one file per task, generated from real issue records.
- `runs/` — recorded runs: a JSON of verdicts plus the exact patch file applied per task (`runs/patches/`).

## Run protocol (`run_task`)

1. `git worktree add --detach <tmp> <failing_revision>` on the source repo — an isolated checkout; the agent-visible history ends at the failing revision, so the fix commit is never present.
2. Write the hidden test's `setup` files into the worktree (a fixture app, a check script).
3. Run `hidden_test.cmd` — expected to **fail** (non-zero). If it passes at the failing revision the task is broken, not solved.
4. Apply the patch: the recorded `runs/patches/<id>.patch`, or — for `run` with no patch — the live `git diff --binary <failing>..<fix>` recomputed from the repo. Binary mode is required: real fixes can touch images.
5. Run the test again — expected to **pass**.

Result: `{baseline_fail, patched_pass, output}`. A task is healthy only when both hold. Patch-apply failures are recorded in the output (with git's stderr), not raised, so a broken submission scores `fail` instead of crashing the bench.

## Replay

`replay` re-executes every task in a recorded run with the recorded patch and compares each verdict to the stored one. A run is reproducible only if every task re-scores identically. This is the default (free, offline) path.

## Platform notes

- Patch files are written as **bytes**. Text-mode writes CRLF-mangle context lines on Windows and `git apply` rejects the patch (found and fixed during bring-up — see the issue register).
- `git -C <worktree> apply <patch>` resolves relative paths inside the worktree; the runner always resolves the patch to an absolute path first.
- Worktrees are removed (`--force`) after each task; temp dirs are under the system temp, never inside the source repo.

## Boundary

Fix Bench never calls a model. It scores a *patch*, not a reasoning trace. Who produced the patch (a human fix commit, an agent run) is metadata in the recorded run — the scoring path is identical either way.
