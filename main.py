import warnings

from wsb import config as C
from wsb import data, panel, sentiment

warnings.filterwarnings("ignore")


def main():
    print("loading data")
    data.fetch_raw()
    posts = data.load_posts()
    annotated = data.load_annotated()
    prices = data.load_prices()

    print("scoring post sentiment")
    posts["sent"] = sentiment.score_posts(posts, annotated)

    print("building the daily table")
    daily, posts = panel.build_panel(posts, prices)
    C.PROCESSED.mkdir(parents=True, exist_ok=True)
    daily.to_csv(C.PROCESSED / "panel.csv", index=False)
    print(f"done: {len(daily)} rows written to data/processed/panel.csv")


if __name__ == "__main__":
    main()
