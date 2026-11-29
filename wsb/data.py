import re
import shutil
import urllib.request

import numpy as np
import pandas as pd

from . import config as C

URL_RE = re.compile(r"https?://\S+")
ZENODO_URL = ("https://zenodo.org/api/records/5851847/files/"
              "annotation%20file%203600%20done%201142022.csv/content")


def fetch_raw():
    C.RAW.mkdir(parents=True, exist_ok=True)
    if not C.POSTS_CSV.exists():
        import kagglehub
        src = kagglehub.dataset_download("gpreda/reddit-wallstreetsbets-posts")
        shutil.copy(f"{src}/reddit_wsb.csv", C.POSTS_CSV)
    if not C.ANNOTATED_CSV.exists():
        urllib.request.urlretrieve(ZENODO_URL, C.ANNOTATED_CSV)
    if not C.PRICES_CSV.exists():
        download_prices()


def load_posts():
    p = pd.read_csv(C.POSTS_CSV)
    p["ts"] = pd.to_datetime(p["created"], unit="s", utc=True).dt.tz_convert(C.TZ)
    p = p[p["ts"] >= pd.Timestamp(C.REDDIT_START, tz=C.TZ)]
    p = p.drop_duplicates("id").reset_index(drop=True)
    text = p["title"].fillna("") + " " + p["body"].fillna("")
    p["text"] = text.str.replace(URL_RE, " ", regex=True).str.strip()
    return p


def load_annotated():
    a = pd.read_csv(C.ANNOTATED_CSV, encoding_errors="replace")
    a["Support"] = a["Support"].str.strip().str.lower()
    a = a[a["Support"].isin(["y", "n", "u", "i"])].dropna(subset=["Text"]).copy()
    a["text"] = (a["Text"].str.replace("&amp;", "&").str.replace("&gt;", ">")
                 .str.replace(URL_RE, " ", regex=True))
    a["label"] = a["Support"].map({"y": 1, "n": -1, "u": 0, "i": 0})
    return a.reset_index(drop=True)


def download_prices():
    import yfinance as yf

    frames = []
    for t in C.TICKERS:
        d = yf.download(t, start=C.PRICE_START, end=C.PRICE_END, auto_adjust=True,
                        progress=False, threads=False, multi_level_index=False)
        d = d.reset_index()
        d.columns = [c.lower() for c in d.columns]
        d["ticker"] = t
        frames.append(d[["date", "ticker", "open", "close", "volume"]])
    pd.concat(frames).to_csv(C.PRICES_CSV, index=False)


def load_prices():
    px = pd.read_csv(C.PRICES_CSV, parse_dates=["date"]).sort_values(["ticker", "date"])
    g = px.groupby("ticker")
    px["ret"] = np.log(px["close"] / g["close"].shift(1))
    px["absret"] = px["ret"].abs()
    px["logvol"] = np.log(px["volume"])
    normal = g["logvol"].transform(lambda s: s.shift(1).rolling(20).mean())
    px["abvol"] = px["logvol"] - normal
    return px.reset_index(drop=True)
