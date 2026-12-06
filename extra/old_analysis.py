"""Earlier, more detailed version of the analysis (not on the poster).

Run from the repository root with: python -m extra.old_analysis
"""
import warnings

import pandas as pd

from extra import granger as goal2
from extra import old_prediction as goal3
from extra import plots
from wsb import config as C
from wsb import data, sentiment
from wsb import panel as goal1

OUT = C.ROOT / "extra" / "results"

warnings.filterwarnings("ignore")


def table(df, digits=3):
    return df.round(digits).to_markdown()


def main():
    print("loading data")
    data.fetch_raw()
    posts = data.load_posts()
    annotated = data.load_annotated()
    prices = data.load_prices()

    print("sentiment")
    sent_eval = sentiment.evaluate(annotated)
    posts["sent"] = sentiment.score_posts(posts, annotated)

    print("goal 1: daily measures")
    panel, posts = goal1.build_panel(posts, prices)
    summary = goal1.summary(panel)

    print("goal 2: who moves first")
    adf = goal2.stationarity(panel)
    ccfs = {
        "mentions vs abs. return": goal2.cross_correlation(panel, "attn", "absret"),
        "mentions vs abnormal volume": goal2.cross_correlation(panel, "attn", "abvol"),
        "sentiment vs return": goal2.cross_correlation(panel, "sent", "ret"),
    }
    granger_all = goal2.granger_table(panel)
    granger_late = goal2.granger_table(panel[panel["date"] >= C.SQUEEZE_END])
    diffed = goal2.differenced(panel)
    adf_diff = goal2.stationarity(diffed).loc[["attn", "absret"]]
    granger_diff = goal2.granger_table(diffed)
    granger_diff_late = goal2.granger_table(diffed[diffed["date"] >= C.SQUEEZE_END])

    print("goal 3: prediction")
    pred, info = goal3.run(panel)

    OUT.mkdir(parents=True, exist_ok=True)
    granger_all.to_csv(OUT / "granger_all.csv", index=False)
    granger_late.to_csv(OUT / "granger_after_squeeze.csv", index=False)
    granger_diff.to_csv(OUT / "granger_differenced.csv", index=False)
    pred.to_csv(OUT / "prediction.csv", index=False)

    plots.timeline(panel)
    plots.cross_correlation(ccfs)
    plots.granger_heatmap({"All days": granger_all, "From 16 Feb (after the squeeze)": granger_late})
    plots.prediction(pred)

    covered = panel[panel["covered"]]
    report = [
        "# WSB vs. Wall Street: results",
        "",
        f"{len(posts):,} posts, {covered['date'].nunique()} trading days with Reddit data "
        f"({covered['date'].min():%d %b} – {covered['date'].max():%d %b %Y}).",
        "",
        "## Sentiment check on the annotated comments",
        "",
        table(sent_eval),
        "",
        "## Goal 1: daily measures",
        "",
        table(summary.T),
        "",
        "![timeline](figures/timeline.png)",
        "",
        "## Goal 2: who moves first",
        "",
        "ADF test p-values (below 0.05 means the series is stationary):",
        "",
        table(adf),
        "",
        "Cross-correlations, average over the four stocks:",
        "",
        table(pd.DataFrame({k: v["average"] for k, v in ccfs.items()}), 2),
        "",
        "![cross-correlation](figures/cross_correlation.png)",
        "",
        "Granger tests, all days:",
        "",
        granger_all.round(3).to_markdown(index=False),
        "",
        "Granger tests from 16 Feb:",
        "",
        granger_late.round(3).to_markdown(index=False),
        "",
        "Number of stocks with p < 0.05 at lag 1:",
        "",
        goal2.summary(granger_all).merge(goal2.summary(granger_late), on=["direction", "test"],
                                         suffixes=(" (all days)", " (from 16 Feb)"))
        .to_markdown(index=False),
        "",
        "![granger](figures/granger.png)",
        "",
        "### Robustness: day-to-day changes",
        "",
        "GME mentions and GME absolute return both fade from January to August, so the ADF "
        "test can't confirm they are stationary, and two series sharing a trend can look "
        "related through the trend alone. Repeating the mention / abs. return tests on "
        "day-to-day changes (today minus yesterday) removes that trend.",
        "",
        "ADF p-values of the changes:",
        "",
        table(adf_diff),
        "",
        "Number of stocks with p < 0.05 at lag 1, using changes:",
        "",
        goal2.summary(granger_diff).merge(goal2.summary(granger_diff_late),
                                          on=["direction", "test"],
                                          suffixes=(" (all days)", " (from 16 Feb)"))
        .to_markdown(index=False),
        "",
        "## Goal 3: prediction",
        "",
        f"Trained on {info['train_rows']} rows before {C.TEST_START}, tested on "
        f"{info['test_rows']} rows ({info['test_from']:%d %b} – {info['test_to']:%d %b}).",
        "",
        pred.round(3).to_markdown(index=False),
        "",
        "![prediction](figures/prediction.png)",
        "",
    ]
    (OUT / "report.md").write_text("\n".join(report), encoding="utf-8")
    print("done, see extra/results/report.md")


if __name__ == "__main__":
    main()
