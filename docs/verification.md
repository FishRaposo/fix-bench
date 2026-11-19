# Verification — Fix Bench

Dated results of the real verification commands, run 2026-11-19 on this repo.

| Step | Command | Result |
|---|---|---|
| Unit suite | `python -m unittest discover -s tests -v` | 10 tests — PASS |
| Task admission | `python -m fix_bench run <task>` (×6) | every task: `baseline_fail: true`, `patched_pass: true` |
| Recorded replay | `python -m fix_bench replay runs/2026-11-19-reference.json` | `ok: true` — 6/6 verdicts reproduce |
| Flakiness pass | each task executed ≥2× (admission run + replay) | identical verdicts both times |
| Static page | `python scripts/build_page.py` | `site/index.html` written, zero off-origin assets |
| Cards | `python scripts/cards.py` | 3 PNGs at 1000×750 |

## Task admission detail

| Task | Baseline (must fail) | Patched (must pass) |
|---|---|---|
| rs-env-test-infra | `FALSE-POSITIVE still fires: env-misconfig:playwright.config.ts:1` | `clean` |
| rs-env-commented-decls | `FALSE-POSITIVE still fires: env-misconfig:lib/flags.ts:1` | `clean` |
| rs-deploy-env-backed | `FALSE-POSITIVE still fires: deploy-misconfig:lib/api.ts:1` | `clean` |
| rs-a11y-light-palette | `light-palette classes present: […]` | `theme tokens only` |
| dd-readme-proof-image | `README embeds no proof image` | `README embeds docs/images/portfolio/cover.png` |
| da-verification-count-drift | `doc claims 44, suite collects 54` | `doc matches suite: 54` |

## One command

```bash
python scripts/verify.py        # unittest discover -s tests -v
```

`verify.py` runs the unit suite, which includes a real end-to-end task (`dd-readme-proof-image` against a real worktree) plus inventory and format checks. The six-task admission sweep and the replay are the heavier proofs — both re-run in the table above.
