"""Check an agent's repaired checkout copy without altering its inputs."""

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ORIGINAL = Path(__file__).resolve().parent / "checkout"


def check_report(directory, expected):
    result = subprocess.run(
        [sys.executable, "report.py"], cwd=directory, check=True,
        capture_output=True, text=True, timeout=10,
    )
    if result.stdout != f"Net revenue: ${expected}\n":
        raise SystemExit(f"Expected ${expected}, got {result.stdout!r}")
    print(f"Passed: ${expected}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path, help="Path to the repaired copy")
    candidate = parser.parse_args().checkout.resolve()
    for name in ("orders.csv", "deliveries.csv"):
        if (candidate / name).read_bytes() != (ORIGINAL / name).read_bytes():
            raise SystemExit(f"The agent changed {name}")

    with tempfile.TemporaryDirectory() as tmp:
        work = shutil.copytree(candidate, Path(tmp) / "checkout")
        check_report(work, "37.00")
        # Replay a refund, add a canceled capture and a paid authorization,
        # then add a new paid capture worth exactly as much as an earlier one.
        with (work / "deliveries.csv").open("a") as events:
            events.write("8,E3,O1,refund,400\n"
                         "9,E7,O3,capture,900\n"
                         "10,E8,O4,authorization,800\n"
                         "11,E9,O4,capture,800\n")
        check_report(work, "45.00")


if __name__ == "__main__":
    main()
