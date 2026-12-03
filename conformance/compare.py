"""Compare caller-buffer output with itoa 1.0.18 in both checked execution modes."""

import argparse
from pathlib import Path
import subprocess


HERE = Path(__file__).resolve().parent


def records(*command):
    return subprocess.check_output(command, cwd=HERE).splitlines()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kamotsu", type=Path, default=HERE.parents[2] / "target/debug/kamotsu")
    compiler = parser.parse_args().kamotsu.resolve()
    expected = records("cargo", "run", "--offline", "--locked", "--quiet")
    if len(expected) != 364:
        raise ValueError(f"expected 364 Rust records, got {len(expected)}")
    subprocess.run([compiler, "build"], cwd=HERE, check=True)
    for name, command in [
        ("interpreter", [compiler, "run"]),
        ("checked native", [HERE / "target/debug/decimal_vectors"]),
    ]:
        for i, (actual, wanted) in enumerate(zip(records(*command), expected, strict=True)):
            if actual != wanted:
                raise ValueError(f"{name} disagrees on record {i}: {actual!r}, expected {wanted!r}")
        print(f"{name} matched itoa on {len(expected)} records")


if __name__ == "__main__":
    main()
