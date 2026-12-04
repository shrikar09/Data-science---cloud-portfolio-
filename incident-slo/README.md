# Request availability and error budgets

A Python CLI that aggregates request counts across disjoint time windows to
measure availability and error-budget consumption. It weights windows by
their request volume and uses exact rational arithmetic for budget calculations.

Run with Python 3. No third-party dependencies are required.

```sh
python slo.py sample.csv --target 0.999
```

The synthetic example records 33 failed requests over 30,000 requests. At a
99.9% objective, the budget is 30 failures. Availability is 99.890%, 110.0%
of the budget is consumed, and the budget is exceeded by three failures.

Before using production exports, ensure each row represents a distinct
window and uses the same definition of failure. The CLI sums the supplied
windows and does not infer the reporting period or detect duplicated windows.

## Public traffic case study

[Open the error-budget notebook](error-budget.ipynb) to examine how observed Wikimedia traffic volumes affect the budget for a hypothetical incident. The failure count and target are modelling assumptions. Open in Google Colab from GitHub or install `jupyterlab` and `'matplotlib>=3.6,<4'` into a local Python environment, then run all cells. The cells ran in a fresh Python process and generated both charts. Jupyter kernel and Colab execution were not verified.
