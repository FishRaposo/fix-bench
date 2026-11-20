# Changelog

## [0.1.0] — 2026-11-19

First working version: a deterministic benchmark of six real bug-fix tasks drawn
from registered issues in three sibling portfolio repos.

### Added

- A runner that checks out the failing revision in a detached git worktree,
  writes the hidden test (must fail), applies the patch, and re-tests (must pass).
- A replay mode that re-scores a recorded run and compares verdicts, offline.
- Six admitted tasks across `rescue-scanner`, `deploy-doctor` and `docs-answer`,
  each with its source issue id, failing revision and fix commit.
- A recorded run (`runs/2026-11-19-reference.json`, 6/6 reproduced) and a static
  page.
- `docs/TASK_FORMAT.md`, `docs/SCORING.md`, `docs/RESULTS.md` and
  `docs/CASE_STUDY.md`.

### Fixed

- Windows text-mode writes CRLF-mangled generated patches, so `git apply` rejected
  them ([`docs/issues/2026-11-19-patch-crlf-mangled`](docs/issues/2026-11-19-patch-crlf-mangled.json)).
- A plain patch could not carry binary fixes (an accessibility fix touching PNGs)
  until `--binary` ([`docs/issues/2026-11-19-patch-binary-gap`](docs/issues/2026-11-19-patch-binary-gap.json)).
- `replay` passed a repo-relative patch path to `git -C <worktree> apply`, which
  resolved it inside the worktree and exited 128
  ([`docs/issues/2026-11-19-replay-relative-patch-path`](docs/issues/2026-11-19-replay-relative-patch-path.json)).
