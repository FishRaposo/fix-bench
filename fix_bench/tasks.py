"""Task format + loader. A task pins a real fixed bug: source repo,
failing revision, fix commit, and a hidden test that fails before and
passes after. Validation rejects missing fields or a task that leaks
its answer in the statement."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

REQUIRED = ("id", "repo", "repo_path", "failing_revision", "fix_commit",
            "statement", "hidden_test", "runtime", "issue_id")


@dataclass
class Task:
    id: str; repo: str; repo_path: str; failing_revision: str
    fix_commit: str; statement: str; runtime: str; issue_id: str
    hidden_test: dict  # {setup: {path: content}, cmd: [...], expect: str}

    @staticmethod
    def load(path: Path) -> "Task":
        d = json.loads(path.read_text(encoding="utf-8"))
        missing = [k for k in REQUIRED if k not in d]
        if missing:
            raise ValueError(f"{path.name}: missing fields {missing}")
        ht = d["hidden_test"]
        if not isinstance(ht.get("cmd"), list) or not ht["cmd"]:
            raise ValueError(f"{path.name}: hidden_test.cmd must be a command list")
        if not isinstance(ht.get("setup", {}), dict):
            raise ValueError(f"{path.name}: hidden_test.setup must be a map")
        # answer-leak guard: the statement must not name the fix
        fix_words = {w.lower() for w in str(d.get("statement", "")).split()
                     if len(w) > 5} & set(str(d.get("root_cause_hint", "")).lower().split())
        if "root_cause_hint" in d and fix_words:
            raise ValueError(f"{path.name}: statement leaks the root cause")
        return Task(**{k: d[k] for k in REQUIRED})


def load_all(tasks_dir: Path) -> list[Task]:
    return [Task.load(p) for p in sorted(tasks_dir.glob("*.json"))]
