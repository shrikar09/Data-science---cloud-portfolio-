"""Compare one-day-ahead forecasts on a chronological holdout."""

from datetime import date, timedelta
from random import Random
from statistics import mean


def synthetic_sales(days=140):
    rng = Random(42)
    start = date(2026, 1, 1)
    weekday_effect = (0, 1, 3, 9, 24, 38, 18)
    return [
        round(25 + day * 0.35 + weekday_effect[(start + timedelta(days=day)).weekday()]
              + rng.gauss(0, 3))
        for day in range(days)
    ]


def evaluate(sales, holdout=28):
    """Use only observations available before each forecast date."""
    if holdout < 1 or len(sales) - holdout < 28:
        raise ValueError("Provide at least 28 history days and one holdout day.")

    baseline_errors = []
    adjusted_errors = []
    for day in range(len(sales) - holdout, len(sales)):
        baseline = sales[day - 7]
        weekly_change = mean(sales[i] - sales[i - 7] for i in range(day - 21, day))
        baseline_errors.append(abs(sales[day] - baseline))
        adjusted_errors.append(abs(sales[day] - baseline - weekly_change))
    return mean(baseline_errors), mean(adjusted_errors)


if __name__ == "__main__":
    seasonal, adjusted = evaluate(synthetic_sales())
    print(f"Seasonal naive MAE: {seasonal:.2f} tickets")
    print(f"Trend-adjusted seasonal MAE: {adjusted:.2f} tickets")
