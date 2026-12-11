
"""Compare regenerated statistics against v1.0."""

import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

BASELINE = ROOT / "results" / "baseline_v1.0"
RESULTS = ROOT / "results"

REL_TOL = 1e-8
ABS_TOL = 1e-10

FILES = [
    "tmax_statistics.csv",
    "monthly_tmax.csv",
    "autumn_tmax.csv"
]


def read_csv(path):

    with path.open(
        encoding="utf-8-sig",
        newline=""
    ) as f:

        return list(csv.reader(f))


def compare_file(filename):

    expected = read_csv(BASELINE / filename)
    actual = read_csv(RESULTS / filename)

    if not expected or not actual:
        raise ValueError(f"{filename}: empty file")

    if expected[0] != actual[0]:
        raise ValueError(f"{filename}: header mismatch")

    if len(expected) != len(actual):
        raise ValueError(f"{filename}: row count mismatch")

    checked = 0

    for row_number, (old, new) in enumerate(
        zip(expected[1:], actual[1:]),
        start=2
    ):

        if len(old) != len(new):
            raise ValueError(
                f"{filename}: column count mismatch"
            )

        for column, (a, b) in enumerate(zip(old, new)):

            try:
                x = float(a)
            except ValueError:

                if a != b:
                    raise ValueError(
                        f"{filename}: label mismatch "
                        f"at row {row_number}"
                    )

                continue

            y = float(b)

            if not (
                math.isfinite(x) and math.isfinite(y)
            ):
                raise ValueError(
                    f"{filename}: non-finite value"
                )

            # Counts and month indices must match exactly.
            field = expected[0][column].lower()
            label = old[0].lower()

            exact = (
                column == 0
                or "paired" in field
                or "month" == field
                or (
                    column == 1
                    and (
                        "paired" in label
                        or "eligible years" in label
                    )
                )
            )

            if exact:
                matched = x == y
            else:
                matched = math.isclose(
                    x,
                    y,
                    rel_tol=REL_TOL,
                    abs_tol=ABS_TOL
                )

            if not matched:
                raise ValueError(
                    f"{filename}, row {row_number}: "
                    f"expected {x}, obtained {y}"
                )

            checked += 1

    print(
        f"PASS: {filename} "
        f"({checked} numerical values checked)"
    )

    return checked


def main():

    total = sum(
        compare_file(filename)
        for filename in FILES
    )

    print(f"\nRelative tolerance: {REL_TOL}")
    print(f"Absolute tolerance: {ABS_TOL}")
    print(f"Total numerical values checked: {total}")
    print("All numerical tolerance checks passed.")


if __name__ == "__main__":
    main()
