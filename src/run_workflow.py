
"""Run the reproducible Tmax workflow and report elapsed time."""

import sys
import time
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():

    start = time.perf_counter()

    print("Verifying raw data...", flush=True)

    subprocess.run(
        [
            sys.executable,
            "-X", "utf8",
            str(ROOT / "src/verify_checksums.py")
        ],
        cwd=ROOT,
        check=True
    )

    print("\nRunning Tmax analysis...", flush=True)

    subprocess.run(
        [
            sys.executable,
            "-X", "utf8",
            str(ROOT / "src/analysis_tmax.py")
        ],
        cwd=ROOT,
        check=True
    )


    print("\nChecking numerical reproducibility...", flush=True)

    subprocess.run(
        [
            sys.executable,
            "-X", "utf8",
            str(ROOT / "src/verify_results.py")
        ],
        cwd=ROOT,
        check=True
    )

    elapsed = time.perf_counter() - start

    print("\nReproduction completed successfully.")
    print(f"Total execution time: {elapsed:.3f} seconds")


if __name__ == "__main__":
    main()
