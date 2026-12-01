# Ticket demand forecasting

Forecast tomorrow's sales for a synthetic events business. A seasonal naive
forecast repeats the same weekday from last week. The second method adds the
average week-over-week change observed over the previous 21 days.

Run with Python 3 using `python forecast.py`. Both forecasts are evaluated
on the final 28 days with mean absolute error in tickets. Earlier holdout
observations become available after each day, matching daily forecasting.

The simulator includes a weekday pattern and an upward trend. The comparison
measures performance under those assumptions. Real event demand would require
testing on historical data with features such as event dates and promotions.
