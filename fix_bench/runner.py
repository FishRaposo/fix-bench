"""Runner: clean checkout at the failing revision, optional patch,
hidden test. `replay` re-scores a recorded run deterministically."""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path

from .tasks import Task


@dataclass
class Result:
    task_id: str
    baseline_fail: bool    # hidden test failed on the bare failing revision
    patched_pass: bool     # hidden test passed after applying the patch
    output: str


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args],
                          capture_output=True, text=True, check=True).stdout


def _worktree(repo: Path, rev: str, dest: Path) -> None:
    _git(repo, "worktree", "add", "--detach", str(dest), rev)


def run_task(repo_root: Path, task: Task, patch_file: Path | None = None) -> Result:
    """Check out failing revision, run hidden test (expect fail), apply the
    patch (default: the recorded fix diff), run again (expect pass)."""
    repo = Path(task.repo_path)
    if not repo.is_absolute():
        repo = repo_root.parent / task.repo_path
    out_log: list[str] = []
    with tempfile.TemporaryDirectory(prefix="fixbench-") as td:
        wt = Path(td) / "wt"
        _worktree(repo, task.failing_revision, wt)
        try:
            for rel, content in task.hidden_test.get("setup", {}).items():
                p = wt / rel; p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(content, encoding="utf-8")

            def test() -> tuple[int, str]:
                r = subprocess.run(task.hidden_test["cmd"], cwd=wt,
                                   capture_output=True, text=True, timeout=300)
                return r.returncode, (r.stdout + r.stderr)[-2000:]

            rc, log = test()
            baseline_fail = rc != 0
            out_log.append(f"baseline rc={rc}\n{log}")

            patch = (patch_file or _patch_file(repo, task)).resolve()
            try:
                subprocess.run(["git", "-C", str(wt), "apply", str(patch)],
                               check=True, capture_output=True, text=True)
            except subprocess.CalledProcessError as e:
                out_log.append(f"patch apply failed rc={e.returncode}\n{(e.stderr or '')[-1000:]}")
                return Result(task.id, baseline_fail, False, "\n".join(out_log))
            rc2, log2 = test()
            patched_pass = rc2 == 0
            out_log.append(f"patched rc={rc2}\n{log2}")
        finally:
            _git(repo, "worktree", "remove", "--force", str(wt))
    return Result(task.id, baseline_fail, patched_pass, "\n".join(out_log))


def _patch_file(repo: Path, task: Task) -> Path:
    diff = _git(repo, "diff", "--binary", f"{task.failing_revision}..{task.fix_commit}")
    p = Path(tempfile.mkstemp(suffix=".patch")[1])
    p.write_bytes(diff.encode("utf-8"))  # bytes: text mode would CRLF-mangle context lines on Windows
    return p


def replay(repo_root: Path, tasks: list[Task], run_path: Path) -> dict:
    """Re-score a recorded run deterministically: re-executes each task's
    hidden test pair and compares to the recorded verdicts."""
    rec = json.loads(run_path.read_text(encoding="utf-8"))
    by_id = {t.id: t for t in tasks}
    checks = []
    for r in rec["results"]:
        t = by_id[r["task_id"]]
        got = run_task(repo_root, t, repo_root / r["patch"])
        expect = r["result"]
        actual = "pass" if (got.baseline_fail and got.patched_pass) else "fail"
        checks.append({"task_id": t.id, "expected": expect, "actual": actual,
                       "match": expect == actual})
    ok = all(c["match"] for c in checks)
    return {"run": rec.get("id"), "ok": ok, "checks": checks}
