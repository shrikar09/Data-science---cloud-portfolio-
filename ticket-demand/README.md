# Ticket demand forecasting

## Public-data notebook

[Forecasting daily demand](demand-forecasting.ipynb) compares two weekly rules on real Capital Bikeshare rentals. The notebook links to the CC BY 4.0 dataset, downloads the data and includes the evaluated charts.

To run locally with Python 3.12, install dependencies with `python -m pip install 'pandas>=2,<3' 'matplotlib>=3.8,<4' jupyterlab`, open the notebook in JupyterLab and run all cells. You can also open the notebook in Google Colab through **File → Open notebook → GitHub** using this repository path.

The cells ran in a fresh Python process and the notebook passed schema validation. This environment blocked Jupyter kernel socket binding. Colab execution was not checked.

## Original synthetic sales demo

Forecast tomorrow's sales for a synthetic events business. A seasonal naive
forecast repeats the same weekday from last week. The second method adds the
average week-over-week change observed over the previous 21 days.

Run with Python 3 using `python forecast.py`. Both forecasts are evaluated
on the final 28 days with mean absolute error in tickets. Earlier holdout
observations become available after each day, matching daily forecasting.

The simulator includes a weekday pattern and an upward trend. The comparison
measures performance under those assumptions. Real event demand would require
testing on historical data with features such as event dates and promotions.
