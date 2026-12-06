import warnings

import pandas as pd
import statsmodels.api as sm
from statsmodels.tsa.stattools import adfuller

from wsb import config as C

PAIRS = [("attn", "absret"), ("attn", "abvol"), ("sent", "ret")]
NAMES = {"attn": "mentions", "absret": "abs. return", "abvol": "abnormal volume",
         "sent": "sentiment", "ret": "return"}


def stationarity(panel):
    rows = {}
    for t, d in panel[panel["covered"]].groupby("ticker"):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            rows[t] = {v: adfuller(d[v].dropna())[1] for v in NAMES}
    return pd.DataFrame(rows)[C.TICKERS]


def cross_correlation(panel, reddit_var, market_var, max_lag=C.MAX_LAG):
    result = {}
    for t, d in panel.groupby("ticker"):
        result[t] = {k: d[reddit_var].corr(d[market_var].shift(-k))
                     for k in range(-max_lag, max_lag + 1)}
    result = pd.DataFrame(result)[C.TICKERS]
    result["average"] = result.mean(axis=1)
    return result.rename_axis("k")


def granger_p(d, cause, effect, lag):
    # d holds every trading day, so shift(k) is k trading days back; days without
    # Reddit data are NaN and drop out instead of being skipped over
    X = pd.DataFrame({f"{v}_lag{k}": d[v].shift(k)
                      for v in (effect, cause) for k in range(1, lag + 1)})
    X[effect] = d[effect]
    X = X.dropna()
    own = [f"{effect}_lag{k}" for k in range(1, lag + 1)]
    other = [f"{cause}_lag{k}" for k in range(1, lag + 1)]
    restricted = sm.OLS(X[effect], sm.add_constant(X[own])).fit()
    full = sm.OLS(X[effect], sm.add_constant(X[own + other])).fit()
    return full.compare_f_test(restricted)[1]


def differenced(panel, variables=("attn", "absret")):
    # day-to-day changes, removing the slow Jan -> Aug fade that both series share
    panel = panel.sort_values(["ticker", "date"]).copy()
    for v in variables:
        panel[v] = panel.groupby("ticker")[v].diff()
    return panel


def granger_table(panel, lags=(1, 2, 3)):
    rows = []
    for t, d in panel.sort_values("date").groupby("ticker"):
        for reddit_var, market_var in PAIRS:
            for cause, effect, direction in [(reddit_var, market_var, "Reddit -> market"),
                                             (market_var, reddit_var, "market -> Reddit")]:
                row = {"ticker": t, "direction": direction,
                       "test": f"{NAMES[cause]} -> {NAMES[effect]}"}
                for lag in lags:
                    row[f"p_lag{lag}"] = granger_p(d, cause, effect, lag)
                rows.append(row)
    return pd.DataFrame(rows)


def summary(table, alpha=0.05):
    table = table.assign(significant=table["p_lag1"] < alpha)
    return (table.groupby(["direction", "test"])["significant"].sum()
            .rename("tickers with p < 0.05").reset_index())
