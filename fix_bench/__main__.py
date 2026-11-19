"""python -m fix_bench {list,run,record,replay}"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from .runner import replay, run_task
from .tasks import load_all

ROOT = Path(__file__).resolve().parent.parent
TASKS = ROOT / "tasks"


def main() -> int:
    cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
    tasks = load_all(TASKS)
    if cmd == "list":
        print(json.dumps([{"id": t.id, "repo": t.repo, "runtime": t.runtime,
                           "issue": t.issue_id} for t in tasks], indent=1))
    elif cmd == "run":
        tid = sys.argv[2]
        t = next(t for t in tasks if t.id == tid)
        patch = Path(sys.argv[3]) if len(sys.argv) > 3 else None
        r = run_task(ROOT, t, patch)
        print(json.dumps(vars(r), indent=1))
        return 0 if r.baseline_fail and r.patched_pass else 1
    elif cmd == "replay":
        print(json.dumps(replay(ROOT, tasks, Path(sys.argv[2])), indent=1))
    else:
        print(__doc__); return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
