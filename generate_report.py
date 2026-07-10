from __future__ import annotations

import subprocess
import sys
from datetime import datetime
from pathlib import Path


def main() -> int:
    root = Path(__file__).resolve().parent
    report_dir = root / "reports"
    report_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = report_dir / f"report_{timestamp}.html"
    tests_path = root / "tests"
    if not tests_path.exists():
        raise FileNotFoundError(f"Test folder not found: {tests_path}")

    command = [
        sys.executable,
        "-m",
        "pytest",
        str(tests_path),
        f"--html={report_path}",
        "--self-contained-html",
    ]

    print(f"Running pytest and writing HTML report to: {report_path}")
    print(f"Using test folder: {tests_path}")
    subprocess.run(command, check=True, cwd=root)
    print(f"Report generated: {report_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
