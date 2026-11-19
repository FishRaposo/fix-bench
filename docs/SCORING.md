# Scoring

## What is scored

A submission is a **patch file**. The runner applies it to a clean checkout of the failing revision and runs the hidden test. There is no partial credit and no style judgement — the hidden test is the whole score for a task.

| Outcome | Meaning |
|---|---|
| `pass` | hidden test fails at the failing revision and passes after the patch |
| `fail` | patch does not apply, test still fails, or the run errors |

`baseline_fail` is a task-health check, not a score — if the test passes before the patch, the task is broken and the submission's result is meaningless (reported, not credited).

## A recorded run

`runs/<date>-<name>.json`:

```json
{
  "id": "2026-11-19-reference",
  "date": "2026-11-19",
  "agent": "reference-fix",
  "note": "what produced the patches",
  "results": [{"task_id": "...", "patch": "runs/patches/x.patch", "result": "pass"}]
}
```

`python -m fix_bench replay runs/<file>` re-executes each task with the recorded patch and requires every stored verdict to reproduce. A run that does not reproduce is invalid, not a low score.

## Agent runs

A live agent run = the agent is given the statement + the failing checkout (without the hidden test), produces a patch, and the run is recorded like any other. It costs money and runs only on the owner's explicit approval. The scoring path afterwards is identical to the reference run's.

## Publication discipline

Results are published only as a dated table: agent/model, date, task count, pass count — see `docs/RESULTS.md`. Six tasks is a task set, **not a ranking**; every table carries that warning.
