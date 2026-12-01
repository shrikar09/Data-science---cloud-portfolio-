"""Compute request availability and error-budget consumption from CSV windows."""
import argparse
import csv
from fractions import Fraction
from pathlib import Path


def summarise(rows, target):
    if not 0 < target < 1:
        raise ValueError("Target must be between zero and one.")
    requests = failures = 0
    for row in rows:
        count = int(row["requests"])
        errors = int(row["failures"])
        if not 0 <= errors <= count:
            raise ValueError("Each window must satisfy 0 <= failures <= requests.")
        requests += count
        failures += errors
    if requests == 0:
        raise ValueError("Availability requires at least one request.")

    budget = requests * (1 - target)
    return {
        "availability": Fraction(requests - failures, requests),
        "allowed_failures": budget,
        "budget_used": failures / budget,
        "budget_remaining": budget - failures,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--target", type=Fraction, default=Fraction("0.999"))
    args = parser.parse_args()
    try:
        with args.csv_path.open(newline="", encoding="utf-8") as source:
            report = summarise(csv.DictReader(source), args.target)
    except (OSError, ValueError, KeyError) as error:
        parser.error(str(error))

    print(f"Availability: {float(report['availability']):.3%}")
    print(f"Budget consumed: {float(report['budget_used']):.1%}")
    print(f"Budget remaining: {float(report['budget_remaining']):.2f} failures")


if __name__ == "__main__":
    main()
