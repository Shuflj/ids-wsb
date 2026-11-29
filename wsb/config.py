import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
FIGURES = RESULTS / "figures"

POSTS_CSV = RAW / "reddit_wsb.csv"
ANNOTATED_CSV = RAW / "wsb_annotated.csv"
PRICES_CSV = RAW / "prices.csv"

TICKERS = ["GME", "AMC", "BB", "NOK"]
PRICE_START, PRICE_END = "2020-12-01", "2021-09-01"

REDDIT_START = "2021-01-28"
SQUEEZE_END = "2021-02-16"
TEST_START = "2021-05-01"

TZ = "America/New_York"
CLOSE_HOUR = 16

TICKER_PATTERNS = {
    "GME": [re.compile(r"\bgme\b|gamestop|game\s?stop", re.I)],
    "AMC": [re.compile(r"\bamc\b", re.I)],
    "BB": [re.compile(r"\bBB\b"), re.compile(r"\$bb\b|blackberry", re.I)],
    "NOK": [re.compile(r"\bNOK\b"), re.compile(r"\$nok\b|nokia", re.I)],
}

MAX_LAG = 5
