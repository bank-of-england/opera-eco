"""Backtest monthly changes in the UK CPI inflation rate; evaluate the rate itself.

At each vintage the models take monthly differences of all CPI and DMP
series. Both backtests exclude public sector net borrowing. Starting from
the last published inflation rate, each forecast adds the next predicted change.
Dashboard plots and errors compare the resulting rate with observed inflation,
not with a change in inflation or with the CPI price index.
"""

if __package__:
    from .backtest_uk_realtime import run_backtest
else:
    from backtest_uk_realtime import run_backtest


if __name__ == "__main__":
    forecasts = run_backtest(difference_inflation=True)
    forecasts.run_dashboard()
