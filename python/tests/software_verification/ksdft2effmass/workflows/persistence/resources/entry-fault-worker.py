"""Python script entry point for a local synthetic dispatch-entry worker.

No scientific executable runs. The maintained test owner supplies typed fixture
adaptation; process termination intentionally occurs before the fake effect.
"""

import sys
from pathlib import Path

# Resolve the source-mirrored test package and its repository-path helper.
test_root = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(test_root / "ksdft2effmass"), str(test_root)]
from workflows.control.dispatch import (  # noqa: E402
    test__WorkflowRunDispatchEntryCommitter as entry_evidence,
)

if __name__ == "__main__":
    entry_evidence.TestWorkflowRunDispatchEntryCommitter.run_worker(
        Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    )
