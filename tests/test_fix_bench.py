"""Fix Bench suite: task-format validation, inventory rules, and a real
end-to-end task run when the sibling repos are available."""

from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from fix_bench.runner import run_task
from fix_bench.tasks import Task, load_all

ROOT = Path(__file__).resolve().parent.parent
TASKS = ROOT / "tasks"


def _write(d: dict, name: str = "t.json") -> Path:
    p = Path(tempfile.mkdtemp()) / name
    p.write_text(json.dumps(d), encoding="utf-8")
    return p


MINIMAL = {
    "id": "x-task", "repo": "x-repo", "repo_path": "x-repo",
    "failing_revision": "abc1234", "fix_commit": "def5678",
    "statement": "Fix the bug.", "runtime": "python",
    "issue_id": "2026-01-01-some-issue",
    "hidden_test": {"setup": {}, "cmd": ["python", "check.py"]},
}


class TestTaskFormat(unittest.TestCase):
    def test_minimal_loads(self):
        t = Task.load(_write(MINIMAL))
        self.assertEqual(t.id, "x-task")

    def test_missing_field_rejected(self):
        for field in ("failing_revision", "fix_commit", "statement",
                      "hidden_test", "issue_id"):
            d = dict(MINIMAL); del d[field]
            with self.assertRaises(ValueError, msg=field):
                Task.load(_write(d))

    def test_empty_cmd_rejected(self):
        d = dict(MINIMAL)
        d["hidden_test"] = {"setup": {}, "cmd": []}
        with self.assertRaises(ValueError):
            Task.load(_write(d))

    def test_non_dict_setup_rejected(self):
        d = dict(MINIMAL)
        d["hidden_test"] = {"setup": ["a.py"], "cmd": ["python", "a.py"]}
        with self.assertRaises(ValueError):
            Task.load(_write(d))

    def test_bad_json_rejected(self):
        p = Path(tempfile.mkdtemp()) / "bad.json"
        p.write_text("{not json", encoding="utf-8")
        with self.assertRaises(Exception):
            Task.load(p)


class TestInventory(unittest.TestCase):
    def setUp(self):
        self.tasks = load_all(TASKS)

    def test_at_least_five_tasks_two_repos(self):
        self.assertGreaterEqual(len(self.tasks), 5)
        self.assertGreaterEqual(len({t.repo for t in self.tasks}), 2)

    def test_unique_ids(self):
        ids = [t.id for t in self.tasks]
        self.assertEqual(len(ids), len(set(ids)))

    def test_statement_does_not_name_fix(self):
        # The statement may describe the symptom but must not contain the
        # fix commit sha or the patch itself.
        for t in self.tasks:
            self.assertNotIn(t.fix_commit.lower(), t.statement.lower())
            self.assertNotIn("diff --git", t.statement)

    def test_every_task_references_a_real_issue(self):
        register = ROOT.parent / "issue-register" / "issues"
        if not register.exists():
            self.skipTest("central register not checked out next to this repo")
        for t in self.tasks:
            rec = register / t.repo / f"{t.issue_id}.json"
            self.assertTrue(rec.exists(), f"{t.id}: missing record {t.issue_id}")
            d = json.loads(rec.read_text(encoding="utf-8"))
            self.assertTrue(d.get("publishable"), f"{t.id}: {t.issue_id} not publishable")
            self.assertEqual(d.get("status"), "fixed")


class TestEndToEnd(unittest.TestCase):
    """One full real task: checkout at failing rev, hidden test fails,
    fix-range patch applied, hidden test passes."""

    def test_dd_readme_task(self):
        repo = ROOT.parent / "deploy-doctor"
        if not repo.exists():
            self.skipTest("sibling deploy-doctor repo not present")
        t = next(t for t in load_all(TASKS) if t.id == "dd-readme-proof-image")
        r = run_task(ROOT, t)
        self.assertTrue(r.baseline_fail, r.output)
        self.assertTrue(r.patched_pass, r.output)


if __name__ == "__main__":
    unittest.main()
