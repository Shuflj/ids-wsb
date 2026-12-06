# WSB vs. Wall Street: Who Memes First? (H9)

**Authors:** Aleksander Vähk, Georg Mathais Mägi
Project for *Introduction to Data Science* (LTAT.02.002), University of Tartu, autumn 2026.

## Motivation and goal

In January 2021 users of the Reddit forum r/wallstreetbets (WSB) pushed up the price of GameStop (GME) and a few other stocks. We ask whether WSB attention comes together with big price moves of GME, AMC, BB and NOK, and whether it helps to predict **how big tomorrow's price move will be** better than past prices alone.

## Data

| | Source | Notes |
|---|---|---|
| Posts | Kaggle [gpreda/reddit-wallstreetsbets-posts](https://www.kaggle.com/datasets/gpreda/reddit-wallstreetsbets-posts) | 53,187 posts, 28 Jan – 16 Aug 2021; downloaded by `main.py` |
| Prices | Yahoo Finance via `yfinance` | daily, split-adjusted; saved in `data/raw/prices.csv` |
| Annotated comments | Zenodo [5851847](https://zenodo.org/records/5851847) | 5,000 WSB comments labelled bullish/bearish/neutral; used only for the sentiment score in `extra/` |

## What is where

| File | What it does |
|---|---|
| `main.py` | **Step 1.** Downloads missing data and builds the daily table `data/processed/panel.csv` (one row = one stock on one trading day) |
| `analysis.ipynb` | **Step 2.** Baselines, two linear regression models, evaluation and the poster figures |
| `wsb/config.py` | settings: stocks, dates, patterns for finding mentions in post text |
| `wsb/data.py` | downloading and loading posts, prices and annotated comments; daily price moves |
| `wsb/panel.py` | finds mentions, assigns posts to trading days, builds the daily table |
| `wsb/sentiment.py` | sentiment classifier (TF-IDF + logistic regression), only used in `extra/` |
| `results/figures/` | poster figures (PDF and PNG) |
| `extra/` | an earlier, more detailed version of the analysis that is not on the poster: Granger tests, cross-correlations, sentiment, a larger prediction model. Run with `python -m extra.old_analysis`; output in `extra/results/report.md` |

## Method

- **Trading days.** A post counts towards day *t* if it was written after the close of the previous trading day (16:00 New York time) and before the close of day *t*. Weekend posts go to Monday. This keeps posts that react to a finished price move from looking like they predicted it.
- **Attention** is the share of that day's posts that mention the stock. A share is used instead of a count because the number of posts collected per day varies a lot (about 16,000 on 28 January, about 100 on a typical day).
- **Size of the price move** is |log(close today / close yesterday)|, in percent.
- **Models.** Linear regression predicting tomorrow's move size from (a) today's and yesterday's move, (b) the same plus today's attention. The inputs were chosen by training on January–March and checking on April.
- **Evaluation.** Trained on 28 Jan – 30 Apr 2021, tested on 3 May – 16 Aug 2021, measured by mean absolute error (MAE).

## Results

| Model | MAE on May – Aug (percentage points) |
|---|---|
| Always the training average | 4.57 |
| Same as today | 3.80 |
| Price only | 3.57 |
| Price + Reddit attention | **3.25** |

Reddit attention helps a little to predict **how big** tomorrow's move will be. It still helps when the squeeze weeks are left out of training (3.70 vs 3.39). It says nothing about **which way** the price goes.

**Limitations.** The posts are a scraped sample of WSB with an undocumented collection method and gaps (4 May, 2–9 June, 21–30 July); there are only 124 days with Reddit data; the result is an association, not proof that Reddit causes price moves.

## How to repeat the analysis

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py                   # step 1: builds data/processed/panel.csv
jupyter notebook analysis.ipynb  # step 2: run all cells
```

Optional, the earlier analysis: `python -m extra.old_analysis`.
