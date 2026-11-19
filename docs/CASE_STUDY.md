# Case study — Fix Bench

**Offer:** supporting piece (applied-AI / eval engineering evidence)
**Live demo:** <https://fishraposo.github.io/fix-bench/>
**Source:** <https://github.com/FishRaposo/fix-bench>

## The problem

Coding-agent benchmarks lose credibility when tasks are synthetic or the scoring is a vibe check. The portfolio already produces real defects — every repo registers them. The question was whether those records could become a task set where a hidden test decides the score.

## What was built

A runner that checks out the real failing revision in a detached git worktree, drops the hidden-test fixture in, runs it (must fail), applies a patch, runs it again (must pass) — plus a replay mode that re-scores a recorded run deterministically. Six tasks built from register records in three repos: four false-positive/a11y defects in Rescue Scanner, a README-proof gap in Deploy Doctor, and a verification-doc drift in Docs Answer.

## What it proves

Every task was admitted only after `run` showed `baseline_fail` and `patched_pass`, and the recorded run reproduces 6/6 under `replay` — the same check a solver's patch would get. A hub task was dropped when its record turned out `publishable: false` — the admission rule actually gates.

## What it does not prove

Six tasks is not a leaderboard and says nothing general about which agent is better. No agent has been run live — the recorded run replays the reference fix commits. The tasks need the sibling repos checked out; the bench is a local tool, not a hosted eval.

## What went wrong

Three real runner defects during bring-up, all registered: Windows text-mode writes CRLF-mangled generated patches so `git apply` rejected them; a plain `git diff` patch can't carry binary fixes (the a11y fix touches PNGs) until `--binary`; and `replay` passed a repo-relative patch path to `git -C <worktree> apply`, which resolved it inside the worktree and exited 128. All three were found by running real tasks, not by review.

## What I would change

Add the agent-side harness next: a script that hands a solver the statement plus failing checkout (no hidden test), collects its patch, and records the run in the same format — still gated behind an explicit approval flag.
