#!/usr/bin/env python3
"""Draw the README's chart: how much of WallStreetBets' ticker talk was about GameStop in early 2021.

It needs only pandas and matplotlib, and reads only the data in this repo.
"""
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.dates import DateFormatter, MonthLocator
from matplotlib.ticker import PercentFormatter

FILES = ("data/sentiment/reddit_sentiment_1.csv", "data/sentiment/reddit_sentiment.csv")
COLOURS = {"GME": "#257de0", "AMC": "#f47230", "BB": "#00b894"}
NAMES = {"GME": "GameStop (GME)", "AMC": "AMC", "BB": "BlackBerry (BB)"}
INK, GREY, GRID = "#191919", "#666666", "#e5e5e5"


def daily_share(symbols: list[str]) -> pd.DataFrame:
    """Return each ticker's daily average share of all ticker mentions, from 0 to 1."""
    columns = [f"{s}_frequency" for s in symbols]
    df = pd.concat(pd.read_csv(f, usecols=["Date", *columns]) for f in FILES)
    df["Date"] = pd.to_datetime(df["Date"], format="ISO8601")
    # An empty cell means that the ticker was hardly mentioned at that time.
    df = df.set_index("Date").sort_index().fillna(0).resample("D").mean()
    df.columns = symbols
    return df


def draw(path: str, start: str = "2021-01-01", end: str = "2021-03-31") -> None:
    """Save the chart to path. The file name's ending chooses the format."""
    df = daily_share(list(COLOURS))[start:end]
    plt.rcParams.update({"font.family": "sans-serif", "font.size": 11, "text.color": INK, "svg.hashsalt": "wsb"})
    fig, ax = plt.subplots(figsize=(9, 4.6), facecolor="white")
    for symbol, colour in COLOURS.items():
        ax.plot(df.index, df[symbol], color=colour, linewidth=2, solid_capstyle="round", label=NAMES[symbol])

    top = df["GME"].idxmax()
    ax.plot(top, df["GME"].max(), "o", color=COLOURS["GME"], markersize=8, markeredgecolor="white", markeredgewidth=2)
    ax.annotate(f"{df['GME'].max():.0%} on {top.day} {top:%B}", (top, df["GME"].max()), xytext=(0, 9),
                textcoords="offset points", ha="center",
                bbox={"facecolor": "white", "edgecolor": "none", "pad": 1})

    ax.set_ylim(0, df.max().max() * 1.18)
    ax.margins(x=0.01)
    ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
    ax.xaxis.set_major_locator(MonthLocator())
    ax.xaxis.set_major_formatter(DateFormatter("%-d %b %Y"))
    ax.grid(axis="y", color=GRID, linewidth=1)
    ax.set_axisbelow(True)
    ax.spines[["top", "left", "right"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(length=0, pad=6, labelcolor=GREY)
    ax.legend(loc="upper left", ncols=3, frameon=False, borderaxespad=0, handlelength=1.4)
    ax.set_title("Share of all ticker mentions on WallStreetBets, daily average", loc="left", pad=14, fontsize=13)
    fig.tight_layout()
    fig.savefig(path, metadata={"Date": None} if path.endswith(".svg") else None, dpi=130)
    plt.close(fig)


if __name__ == "__main__":
    draw("gamestop.svg")
