"""Exercise the repository's semantic gate on the actual checkout."""
from pathlib import Path
import subprocess
import sys


def test_checkout_semantic_validation():
    subprocess.run(
        [sys.executable, "-m", "automation.cli", "validate-repository"],
        cwd=Path(__file__).resolve().parents[1],
        check=True,
    )
