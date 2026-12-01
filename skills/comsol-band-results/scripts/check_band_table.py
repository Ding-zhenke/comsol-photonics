"""Check a normalized complex-frequency export against an independent sweep plan."""
import argparse
import csv
import math
import sys
from collections import defaultdict
from pathlib import Path


def read_rows(path, required):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"{path}: required columns {sorted(required)}")
        for row in reader:
            if any(not (row[key] or "").strip() for key in required):
                raise ValueError(f"{path}:{reader.line_num}: empty required field")
            yield {key: row[key].strip() for key in required}


def check(plan, raw):
    expected = {}
    for row in read_rows(plan, {"sample", "expected_modes"}):
        sample = row["sample"]
        count = int(row["expected_modes"])
        if sample in expected or count < 1:
            raise ValueError(f"{sample}: duplicate plan key or invalid mode count")
        expected[sample] = count
    if not expected:
        raise ValueError("empty sweep plan")

    modes = defaultdict(set)
    issues = []
    for row in read_rows(raw, {"sample", "mode", "f_real_hz", "f_imag_hz"}):
        sample, mode = row["sample"], int(row["mode"])
        if mode < 1:
            raise ValueError(f"{sample}: mode must be a positive solution index")
        if mode in modes[sample]:
            issues.append(f"{sample}: duplicate mode {mode}")
        modes[sample].add(mode)
        if not all(math.isfinite(float(row[key])) for key in ("f_real_hz", "f_imag_hz")):
            issues.append(f"{sample}/{mode}: non-finite frequency")

    for sample, count in expected.items():
        actual = len(modes.get(sample, ()))
        if actual != count:
            issues.append(f"{sample}: expected {count} distinct modes, found {actual}")
    for sample in sorted(modes.keys() - expected.keys()):
        issues.append(f"{sample}: outside the planned sweep")
    return issues, len(expected)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("raw", type=Path)
    args = parser.parse_args()
    try:
        issues, count = check(args.plan, args.raw)
    except (ValueError, OSError, csv.Error) as error:
        print(error, file=sys.stderr)
        return 2
    if issues:
        print("\n".join(issues), file=sys.stderr)
        return 1
    print(f"Verified complex-frequency coverage for {count} planned samples.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
