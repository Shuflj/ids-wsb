import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score
from sklearn.model_selection import cross_val_predict
from sklearn.pipeline import make_pipeline
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

WSB_WORDS = {
    "moon": 3.0, "rocket": 2.5, "tendies": 2.5, "hodl": 2.0, "hold": 1.5, "diamond": 2.0,
    "gem": 2.0, "ape": 1.5, "apes": 1.5, "squeeze": 2.0, "yolo": 1.5, "bullish": 2.5,
    "calls": 1.2, "buy": 1.2, "buying": 1.2, "stonks": 1.5,
    "bearish": -2.5, "puts": -1.5, "sell": -1.5, "selling": -1.5, "bagholder": -2.0,
    "bagholders": -2.0, "dump": -2.0, "crash": -2.5, "drill": -2.0, "overvalued": -2.0,
    "bubble": -2.0, "scam": -2.5, "paper": -1.0,
}


def vader_scores(texts, wsb=False):
    sia = SentimentIntensityAnalyzer()
    if wsb:
        sia.lexicon.update(WSB_WORDS)
    return np.array([sia.polarity_scores(str(t)[:2000])["compound"] for t in texts])


def make_classifier():
    return make_pipeline(
        TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True),
        LogisticRegression(class_weight="balanced", max_iter=2000),
    )


def classifier_scores(model, texts):
    proba = model.predict_proba(list(texts))
    classes = list(model.classes_)
    return proba[:, classes.index(1)] - proba[:, classes.index(-1)]


def to_label(scores, threshold=0.05):
    return np.where(scores > threshold, 1, np.where(scores < -threshold, -1, 0))


def evaluate(annotated):
    texts, y = annotated["text"].tolist(), annotated["label"].to_numpy()

    proba = cross_val_predict(make_classifier(), texts, y, cv=5, method="predict_proba")
    preds = {
        "vader": to_label(vader_scores(texts)),
        "vader_wsb": to_label(vader_scores(texts, wsb=True)),
        "classifier": np.array([-1, 0, 1])[proba.argmax(1)],
    }
    scores = {
        "vader": vader_scores(texts),
        "vader_wsb": vader_scores(texts, wsb=True),
        "classifier": proba[:, 2] - proba[:, 0],
    }

    rows = []
    has_opinion = y != 0
    for name in preds:
        rows.append({
            "method": name,
            "accuracy": accuracy_score(y, preds[name]),
            "macro_f1": f1_score(y, preds[name], average="macro"),
            "auc_bull_vs_bear": roc_auc_score(y[has_opinion] == 1, scores[name][has_opinion]),
        })
    return pd.DataFrame(rows).set_index("method")


def score_posts(posts, annotated):
    model = make_classifier().fit(annotated["text"].tolist(), annotated["label"])
    return classifier_scores(model, posts["text"])
