# Security policy

This is a portfolio project: a small benchmark that applies a patch in a clean
git worktree and runs a hidden test. It has no hosted deployment and no network
access.

It runs task commands from `tasks/*.json` in a temporary worktree. Those tasks
are committed and reviewed, so a task file is executable content — treat a pull
request that changes one with the same care as a code change.

## Reporting a vulnerability

Open a [security advisory](https://github.com/FishRaposo/fix-bench/security/advisories/new)
or email fishraposo@gmail.com with the subject `[fix-bench security]`. Please do
not open a public issue for a security report.

## Supported versions

Security fixes target `main` and the latest tagged release.
