import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from wsb import config as C

FIGURES = C.ROOT / "extra" / "results" / "figures"

BLUE, ORANGE, GRAY, LIGHT = "#2a78d6", "#eb6834", "#8a8984", "#d6d5d0"
GRID, TEXT = "#e8e7e3", "#52514e"

plt.rcParams.update({
    "axes.edgecolor": GRID, "axes.grid": True, "grid.color": GRID, "axes.axisbelow": True,
    "axes.spines.top": False, "axes.spines.right": False, "axes.titleweight": "bold",
    "axes.titlesize": 11, "font.size": 9, "xtick.color": TEXT, "ytick.color": TEXT,
    "axes.labelcolor": TEXT, "legend.frameon": False,
})


def save(fig, name):
    FIGURES.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIGURES / name, dpi=150, bbox_inches="tight")
    plt.close(fig)


def timeline(panel):
    fig, axes = plt.subplots(2, 4, figsize=(14, 5), sharex=True)
    for j, t in enumerate(C.TICKERS):
        d = panel[panel["ticker"] == t]
        axes[0, j].plot(d["date"], d["close"], color=ORANGE, lw=1.8)
        axes[0, j].set_title(t, loc="left")
        axes[1, j].bar(d["date"], d["share"] * 100, width=1, color=BLUE)
        axes[1, j].tick_params(axis="x", rotation=45)
    axes[0, 0].set_ylabel("closing price, USD")
    axes[1, 0].set_ylabel("% of posts mentioning")
    fig.tight_layout()
    save(fig, "timeline.png")


def cross_correlation(ccfs):
    fig, axes = plt.subplots(1, len(ccfs), figsize=(4.5 * len(ccfs), 3.4), sharey=True)
    for ax, (title, cc) in zip(axes, ccfs.items()):
        k = cc.index.to_numpy()
        colors = [ORANGE if x < 0 else BLUE if x > 0 else GRAY for x in k]
        ax.bar(k, cc["average"], color=colors, width=0.7)
        ax.axhline(0, color=TEXT, lw=0.8)
        ax.set_xticks(k)
        ax.set_title(title, loc="left")
        ax.set_xlabel("k (days)")
        ax.text(0.02, 0.97, "← market first", transform=ax.transAxes, va="top", color=TEXT)
        ax.text(0.98, 0.97, "Reddit first →", transform=ax.transAxes, va="top", ha="right",
                color=TEXT)
    axes[0].set_ylabel("corr(Reddit on day t, market on day t+k)\naverage over 4 stocks")
    fig.tight_layout()
    save(fig, "cross_correlation.png")


def granger_heatmap(tables):
    fig, axes = plt.subplots(1, len(tables), figsize=(6 * len(tables), 3.6), sharey=True)
    for ax, (title, table) in zip(axes, tables.items()):
        pivot = table.pivot_table(index=["direction", "test"], columns="ticker",
                                  values="p_lag1")[C.TICKERS]
        labels = [test for _, test in pivot.index]
        ax.imshow(pivot.to_numpy() < 0.05, cmap=matplotlib.colors.ListedColormap([LIGHT, BLUE]),
                  vmin=0, vmax=1, aspect="auto")
        for i in range(pivot.shape[0]):
            for j in range(pivot.shape[1]):
                p = pivot.iloc[i, j]
                ax.text(j, i, f"{p:.3f}", ha="center", va="center",
                        color="white" if p < 0.05 else "black")
        ax.set_xticks(range(len(C.TICKERS)), C.TICKERS)
        ax.set_yticks(range(len(labels)), labels)
        ax.axhline(2.5, color="white", lw=4)
        ax.grid(False)
        ax.set_title(title, loc="left")
    fig.suptitle("Granger test p-values at lag 1 (blue = p < 0.05). Top: Reddit → market, bottom: market → Reddit", x=0.02, ha="left")
    fig.tight_layout()
    save(fig, "granger.png")


def prediction(results):
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.6), gridspec_kw={"width_ratios": [3, 1]})
    series = [("naive", "naive (same as today)", LIGHT), ("own history", "own history", GRAY),
              ("+ other side", "+ other side's features", BLUE)]
    for ax, metric in zip(axes, ["R2", "accuracy"]):
        r = results[results["metric"] == metric]
        x = np.arange(len(r))
        for i, (col, label, color) in enumerate(series):
            bars = ax.bar(x + (i - 1) * 0.26, r[col], width=0.24, color=color, label=label)
            ax.bar_label(bars, fmt="%.2f", fontsize=7.5, color=TEXT, padding=2)
        ax.set_xticks(x, r["predict tomorrow's"])
        ax.axhline(0, color=TEXT, lw=0.8)
        ax.set_ylabel("R² on test period" if metric == "R2" else "accuracy")
    axes[1].set_ylim(0.4, 0.7)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="upper center", ncol=3,
               bbox_to_anchor=(0.5, 1.08))
    axes[0].set_title("Forecasts for May – Aug 2021 (trained on Jan – Apr)", loc="left")
    fig.tight_layout()
    save(fig, "prediction.png")
