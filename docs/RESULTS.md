# Results

Dated tables only. With six tasks this is a **task set, not a leaderboard** — the pass counts below describe the recorded run, not a general ranking of agents.

## 2026-11-19 — reference-fix run (re-scored, deterministic)

Patches: each task's recorded fix-range diff (`failing_revision..fix_commit`), stored under `runs/patches/`. Reproduced by `python -m fix_bench replay runs/2026-11-19-reference.json`.

| Task | Source repo | Issue | Baseline | Patched |
|---|---|---|---|---|
| `rs-env-test-infra` | rescue-scanner | `2026-11-19-env-misconfig-test-infra-fp` | fail (FP fires) | pass |
| `rs-env-commented-decls` | rescue-scanner | `2026-11-19-env-misconfig-commented-decls` | fail (FP fires) | pass |
| `rs-deploy-env-backed` | rescue-scanner | `2026-11-19-deploy-misconfig-env-backed-fp` | fail (FP fires) | pass |
| `rs-a11y-light-palette` | rescue-scanner | `2026-11-19-report-a11y-violations` | fail (light classes present) | pass |
| `dd-readme-proof-image` | deploy-doctor | `2026-11-19-readme-no-proof-image` | fail (no image) | pass |
| `da-verification-count-drift` | docs-answer | `2026-11-19-stale-pytest-count-doc` | fail (44 claimed / 54 collected) | pass |

**6/6 reproduced** — 3 source repos, 2026-11-19.

## Runs dropped

| Task | Source repo | Reason |
|---|---|---|
| `hub-ci-web-paths` | hub | Issue record is `publishable: false` (hub repo is private); removed before admission. |

## Notes

- `da-verification-count-drift` is the slow task: its hidden test builds a venv and installs the repo's own requirements to run `pytest --collect-only`. The others are stdlib-only.
- No agent/model rows exist yet; none will appear without an approved live run.
