# WSB vs. Wall Street: Who Memes First? (Project H9)

Does r/wallstreetbets chatter move GME, AMC, BB and NOK, or does Reddit react to what the price already did?

## Running

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python main.py
```

`main.py` downloads any missing data, then writes `results/report.md`, the figures in `results/figures/`, and CSV tables.

## Data

| | Source | Notes |
|---|---|---|
| Posts (53,186) | Kaggle `gpreda/reddit-wallstreetsbets-posts` | Only covers 28 Jan – 16 Aug 2021 |
| Prices | yfinance, daily | split-adjusted |
| Annotated comments (5,001) | Zenodo 5851847 | `Support` label: y = bullish, n = bearish, u/i = neutral |

## Code

| File | Contents |
|---|---|
| `wsb/data.py` | downloading and loading the three datasets, returns, abnormal volume |
| `wsb/sentiment.py` | VADER, VADER with WSB words, TF-IDF + logistic regression |
| `wsb/goal1.py` | ticker mentions, assigning posts to trading days, daily table |
| `wsb/goal2.py` | stationarity, cross-correlations, Granger tests |
| `wsb/goal3.py` | next-day prediction with and without the other side's data |
| `wsb/plots.py` | figures |

## Method

- **Trading days.** A post counts towards day *t* if it was written after the close of *t−1* (16:00 New York time) and before the close of *t*. Weekend posts go to Monday.
- **Attention** is log(1 + number of posts mentioning the ticker), plus the share of that day's posts that mention it. The share matters because the number of posts per day in the dataset depends on the scraper (16,000 posts land on 29 Jan alone).
- **Sentiment.** VADER, VADER with WSB slang, and a TF-IDF classifier trained on the annotated comments were compared using 5-fold cross-validation. The classifier was best and was used to score the posts.
- **Trading activity** is the absolute return and abnormal volume (log volume minus its average over the previous 20 days).
- **Lead/lag.** Cross-correlations at ±5 days and Granger tests in both directions for each stock, repeated without the squeeze weeks (before 16 Feb).
- **Prediction.** Linear and logistic regression, trained on data before 1 May and tested on May – August.

## Results

**Sentiment.** The trained classifier separates bullish from bearish comments far better than VADER (AUC 0.80 vs 0.63 with WSB words, 0.53 without).

**Goal 1.** GME dominates: about 14% of posts mention it, falling from about 50% in late January to a few percent by August. Mentions move with the size of price moves: same-day correlation with absolute return is 0.24–0.48. Sentiment is slightly *negative* in return on the same day (−0.06 to −0.22), so people post bullishly when the price falls.

**Goal 2: a feedback loop, with the market slightly ahead.**

- Cross-correlations are lopsided. Yesterday's absolute return correlates 0.59 with today's mentions. Today's mentions correlate 0.35 with tomorrow's absolute return.
- Granger tests at lag 1, number of stocks with p < 0.05 (out of 4):

| Test | All days | From 16 Feb |
|---|---|---|
| abs. return → mentions | 4 | 2 |
| abnormal volume → mentions | 4 | 2 |
| mentions → abs. return | 4 | 2 |
| mentions → abnormal volume | 0 | 0 |
| sentiment → return | 0 | 0 |
| return → sentiment | 1 | 0 |

Price moves and trading volume both pull people onto WSB. Busy days on WSB are followed by bigger price moves, but not by more volume, and neither mentions nor sentiment say anything about whether the price goes up or down.

**Goal 3.** Trained on January – April, tested on May – August:

| Predict tomorrow's | Naive (same as today) | Own history | + other side |
|---|---|---|---|
| mentions (R²) | 0.41 | 0.50 | 0.50 |
| abs. return (R²) | −0.38 | 0.00 | −0.06 |
| abnormal volume (R²) | 0.51 | 0.49 | 0.50 |
| up or down (accuracy) | 0.55 | 0.59 | 0.56 |

Tomorrow's Reddit attention is fairly predictable, but almost entirely from its own past. Adding the other side's data doesn't improve any forecast out of sample. The volatility from February to April was much higher than later, so a model trained on it can't forecast absolute returns in the calmer summer months. The links found in Goal 2 are real but too weak to forecast with.

## Limitations

- The dataset is a sample of WSB, and the number of posts per day depends on the scraper. There are gaps in early June and late July.
- Daily data only, since yfinance doesn't have intraday prices from 2021.
- The sentiment labels are about GME in *comments*, but the model is applied to *posts* about all four stocks. Only 6% of the labels are bearish, so bearish posts are often missed.
- Standard Granger tests assume constant variance. The squeeze weeks break that assumption, which is part of why results change when those weeks are removed.
- About 124 days per stock is a small sample.
