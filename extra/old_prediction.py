import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import accuracy_score, r2_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from wsb import config as C

MARKET = ["ret", "absret", "abvol"]
REDDIT = ["attn", "share", "sent"]

TASKS = {
    "mentions": ("attn", REDDIT, MARKET),
    "abs. return": ("absret", MARKET, REDDIT),
    "abnormal volume": ("abvol", MARKET, REDDIT),
    "up or down": ("ret", MARKET, REDDIT),
}


def make_features(panel):
    # shift over all trading days, then drop days without Reddit data, so a gap
    # gives a missing lag rather than pairing days a week or two apart
    df = panel.sort_values(["ticker", "date"]).copy()
    g = df.groupby("ticker")
    for v in MARKET + REDDIT:
        df[f"{v}_lag1"] = g[v].shift(1)
    for v in ["attn", "absret", "abvol", "ret"]:
        df[f"next_{v}"] = g[v].shift(-1)
    df = df[df["covered"]]
    df = pd.get_dummies(df, columns=["ticker"], prefix="is", drop_first=True, dtype=float)
    return df.dropna()


def feature_list(variables, df):
    dummies = [c for c in df.columns if c.startswith("is_")]
    return variables + [f"{v}_lag1" for v in variables] + dummies


def run(panel):
    df = make_features(panel)
    train = df[df["date"] < C.TEST_START]
    test = df[df["date"] >= C.TEST_START]

    rows = []
    for task, (target, own, other) in TASKS.items():
        y_train, y_test = train[f"next_{target}"], test[f"next_{target}"]
        classify = task == "up or down"
        if classify:
            y_train, y_test = (y_train > 0).astype(int), (y_test > 0).astype(int)

        row = {"predict tomorrow's": task}
        if classify:
            majority = int(y_train.mean() > 0.5)
            row["naive"] = accuracy_score(y_test, np.full(len(y_test), majority))
        else:
            row["naive"] = r2_score(y_test, test[target])

        for name, variables in [("own history", own), ("+ other side", own + other)]:
            cols = feature_list(variables, df)
            if classify:
                model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
                model.fit(train[cols], y_train)
                row[name] = accuracy_score(y_test, model.predict(test[cols]))
            else:
                model = LinearRegression().fit(train[cols], y_train)
                row[name] = r2_score(y_test, model.predict(test[cols]))
        row["metric"] = "accuracy" if classify else "R2"
        rows.append(row)

    info = {"train_rows": len(train), "test_rows": len(test),
            "test_from": test["date"].min(), "test_to": test["date"].max()}
    return pd.DataFrame(rows), info
