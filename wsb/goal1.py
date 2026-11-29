import numpy as np
import pandas as pd

from . import config as C


def find_mentions(posts):
    for t, patterns in C.TICKER_PATTERNS.items():
        found = np.zeros(len(posts), dtype=bool)
        for pat in patterns:
            found |= posts["text"].str.contains(pat).to_numpy()
        posts[t] = found
    return posts


def add_trading_day(posts, trading_days):
    local = posts["ts"].dt.tz_localize(None)
    day = local.dt.normalize() + pd.to_timedelta((local.dt.hour >= C.CLOSE_HOUR).astype(int), "D")
    idx = trading_days.searchsorted(day)
    posts = posts[idx < len(trading_days)].copy()
    posts["date"] = trading_days[idx[idx < len(trading_days)]]
    return posts


def daily_reddit(posts):
    total = posts.groupby("date").size().rename("total_posts")
    rows = []
    for t in C.TICKERS:
        g = posts[posts[t]].groupby("date")
        d = pd.DataFrame({"mentions": g.size(), "sent": g["sent"].mean()})
        d = pd.concat([total, d], axis=1)
        d["mentions"] = d["mentions"].fillna(0)
        d["ticker"] = t
        rows.append(d.rename_axis("date").reset_index())
    r = pd.concat(rows, ignore_index=True)
    r["attn"] = np.log1p(r["mentions"])
    r["share"] = r["mentions"] / r["total_posts"]
    r.loc[r["mentions"] < 3, "sent"] = 0.0
    return r


def build_panel(posts, prices):
    trading_days = pd.DatetimeIndex(prices["date"].drop_duplicates().sort_values())
    posts = add_trading_day(find_mentions(posts), trading_days)
    reddit = daily_reddit(posts)

    start, end = reddit["date"].min(), reddit["date"].max()
    panel = prices[prices["date"].between(start, end)].merge(
        reddit, on=["date", "ticker"], how="left")
    panel["covered"] = panel["total_posts"].notna()
    return panel.sort_values(["ticker", "date"]).reset_index(drop=True), posts


def summary(panel):
    p = panel[panel["covered"]]
    out = p.groupby("ticker").agg(
        days=("date", "size"),
        total_mentions=("mentions", "sum"),
        mean_mentions=("mentions", "mean"),
        mean_share=("share", "mean"),
        mean_sentiment=("sent", "mean"),
        mean_return=("ret", "mean"),
        std_return=("ret", "std"),
    )
    for name, (a, b) in {"corr_attn_absret": ("attn", "absret"),
                         "corr_attn_abvol": ("attn", "abvol"),
                         "corr_sent_ret": ("sent", "ret")}.items():
        out[name] = p.groupby("ticker").apply(lambda d: d[a].corr(d[b]))
    return out.loc[C.TICKERS]
