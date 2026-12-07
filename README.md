# WSB vs. Wall Street: Who Memes First? (H9)

**Authors:** Aleksander Vähk, Georg Mathais Mägi
Project for *Introduction to Data Science* (LTAT.02.002), University of Tartu, autumn 2026.

## Motivation and goal

In January 2021 users of the Reddit forum r/wallstreetbets (WSB) pushed up the price of GameStop (GME) and a few other stocks. For GME, AMC, BB and NOK we ask:

1. **Who moves first?** Do big price moves bring WSB attention, does attention come before big moves, or both (a feedback loop)?
2. **Does attention help forecasting?** Does it predict how big tomorrow's price move will be better than past prices alone?

## Data

| | Source | Notes |
|---|---|---|
| Posts | Kaggle [gpreda/reddit-wallstreetsbets-posts](https://www.kaggle.com/datasets/gpreda/reddit-wallstreetsbets-posts) | 53,187 posts, 28 Jan – 16 Aug 2021; downloaded by `main.py` |
| Prices | Yahoo Finance via `yfinance` | daily, split-adjusted; saved in `data/raw/prices.csv` |
| Annotated comments | Zenodo [5851847](https://zenodo.org/records/5851847) | 5,000 WSB comments labelled bullish/bearish/neutral; used to train and check the sentiment classifier |

## What is where

| File | What it does |
|---|---|
| `main.py` | **Step 1.** Downloads missing data and builds the daily table `data/processed/panel.csv` (one row = one stock on one trading day) |
| `analysis.ipynb` | **Step 2.** Forecast models and baselines (sections 1–4), who moves first with a Granger check and sentiment (section 5), poster figures (section 6) |
| `wsb/config.py` | settings: stocks, dates, patterns for finding mentions in post text |
| `wsb/data.py` | downloading and loading posts, prices and annotated comments; daily price moves |
| `wsb/panel.py` | finds mentions, assigns posts to trading days, builds the daily table |
| `wsb/sentiment.py` | sentiment classifier (TF-IDF + logistic regression) and its check against VADER |
| `results/figures/` | poster figures (PDF and PNG) |
| `extra/` | an earlier, more detailed version of the analysis: Granger tests, cross-correlations, sentiment, a larger prediction model. Run with `python -m extra.old_analysis`; output in `extra/results/report.md` |

## Method

- **Trading days.** A post counts towards day *t* if it was written after the close of the previous trading day (16:00 New York time) and before the close of day *t*. Weekend posts go to Monday. This keeps posts that react to a finished price move from looking like they predicted it.
- **Attention** is the share of that day's posts that mention the stock. A share is used instead of a count because the number of posts collected per day varies a lot (about 16,000 on 28 January, about 100 on a typical day).
- **Size of the price move** is |log(close today / close yesterday)|, in percent.
- **Who moves first.** For each stock, the rank correlation between yesterday's move and today's attention (market → Reddit) and between today's attention and tomorrow's move (Reddit → market), from 16 February. Before correlating, the previous day's value and the slow January–August fade are removed, because GME attention and GME volatility both shrink over the months and would otherwise look linked in both directions. Significance comes from shifting one series in time by every offset of at least 10 trading days.
- **Granger check.** Does yesterday's value of one series help predict the other beyond its own yesterday? Robust (HC3) standard errors and a time trend in every model. AMC, BB and NOK pass the ADF stationarity test; GME attention does not, so for GME we also test day-to-day changes in attention.
- **Forecast.** Linear regression predicting tomorrow's move size from (a) today's and yesterday's move, (b) the same plus today's attention, (c) today's and yesterday's move plus the average move over the last 20 trading days, a stronger baseline without Reddit data, (d) (c) plus today's attention. The inputs were chosen by training on January–March and checking on April. Trained on 28 Jan – 30 Apr 2021, tested on 3 May – 16 Aug 2021, measured by mean absolute error (MAE).
- **Sentiment.** A TF-IDF + logistic regression classifier trained on the labelled comments scores every post from bearish (−1) to bullish (+1); `sent` is the day's average over posts mentioning the stock (neutral on days with fewer than 3 such posts). It is tested with the same lead/lag method as attention, using the return with its sign.

## Results

**Price moves tend to come first and Reddit attention follows. We found no clear sign of the reverse.** The evidence is moderate (rank correlations around 0.3) and clear for two of the four stocks.

| Stock | Market → Reddit (rank corr. / Granger p) | Reddit → market (rank corr. / Granger p) |
|---|---|---|
| AMC | **0.33 / 0.003** | 0.01 / 0.20 |
| NOK | **0.29 / 0.02** | 0.03 / 0.83 |
| GME | 0.15 / 0.90 | 0.07 / 0.45 |
| BB | −0.07 / 0.74 | 0.14 / 0.12 |

From 16 February, with the slow fade and the previous day removed. Bold = significant at 5%. For AMC and NOK, attention tends to rise the day after a big price move. We found no stock with a clear link from attention to the next day's move, so our data do not support a feedback loop (which is not the same as showing there is none). Without removing the fade, GME looks linked in both directions (0.33 and 0.31), but that comes from attention and volatility fading together.

**Forecast**

| Model | MAE on May – Aug (percentage points) |
|---|---|
| Always the training average | 4.57 |
| Same as today | 3.80 |
| Price only | 3.57 |
| Price, last 20 days | 3.23 |
| Price + Reddit attention | 3.25 |
| Price, last 20 days + Reddit attention | **3.14** |

Reddit attention helps a little to predict **how big** tomorrow's move will be, about as much as the average move of the last 20 days does without any Reddit data. On top of the 20-day average it still lowers the error slightly (3.23 to 3.14; without the squeeze weeks in training 3.29 to 3.24). Given the results above, this possibly reflects how "hot" a stock is lately rather than Reddit moving prices. At most it is a risk signal. It says nothing about **which way** the price goes.

**Sentiment**

The classifier separates bullish from bearish labelled comments with AUC 0.80 (VADER: 0.53, VADER with WSB words: 0.63, 5-fold cross-validation). With the same lead/lag test as above, from 16 February, no stock shows sentiment leading the next day's return (all p ≥ 0.11). NOK shows return → sentiment (p = 0.02), but only 29 of its 108 days have 3 or more posts, so we do not read much into it.

**Limitations.** The posts are a scraped sample of WSB with an undocumented collection method and gaps (4 May, 2–9 June, 21–30 July); there are only 124 days with Reddit data; the results are associations, not proof of what causes what; news could drive both attention and prices.

## How to repeat the analysis

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py                   # step 1: builds data/processed/panel.csv
jupyter notebook analysis.ipynb  # step 2: run all cells
```

Optional, the earlier analysis: `python -m extra.old_analysis`.
