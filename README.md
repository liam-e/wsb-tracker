# WSB Tracker

Counts how often each stock is mentioned on Reddit's
[r/wallstreetbets](https://www.reddit.com/r/wallstreetbets/), scores how positive or negative those posts are, and
charts both over time. It ran as a website during the
[GameStop short squeeze](https://en.wikipedia.org/wiki/GameStop_short_squeeze) of 2021.

![Line chart of January to March 2021. GameStop's share of ticker mentions jumps from 3% to 17% in mid-January and peaks
at 28% on 3 February, while AMC and BlackBerry stay at about 10% or below](gamestop.svg)

GameStop went from about 3% of all ticker mentions on 13 January 2021 to 17% two days later, almost two weeks before its
share price peaked on 28 January.

## How it works

1. **Collect:** every 15 to 30 minutes, `sentiment_words.py` fetched the newest post titles through Reddit's API with `praw`.
2. **Find tickers:** it kept the words in capitals that are real ticker symbols, less a list of ordinary words that look
   like one.
3. **Score:** NLTK's VADER model rated each title from -1 (negative) to 1 (positive). Titles close to neutral, between
   -0.3 and 0.3, were left out.
4. **Save:** each ticker's share of all mentions and its average score became one row of a CSV.
5. **Chart:** `sentiment_charts.py` drew the trends, `daily_charts.py` drew price charts for the most mentioned stocks,
   and `generate_html.py` put them on the website.

## The data

`data/sentiment/` holds what it recorded: over 17,000 snapshots of more than 400 tickers, from 30 November 2020 to
3 July 2021. In each CSV, `GME_frequency` is GameStop's share of all ticker mentions, and `GME_sentiment` its average
score. An empty cell means that the ticker was hardly mentioned.

Some limits to keep in mind:

- Only titles were read, not the posts or comments.
- Posts by bots are counted.
- VADER wasn't made for WallStreetBets' slang, so the scores are rough.

## Draw the chart

This needs only [uv](https://docs.astral.sh/uv/), and no Reddit account:

```sh
uv run --no-project --with pandas --with matplotlib python gamestop_chart.py
```

To see other stocks or dates, change `COLOURS` and `NAMES`, or `start` and `end`, in `gamestop_chart.py`.

## Status

Not maintained, and the website is gone. Apart from `gamestop_chart.py`, the scripts were written for the library
versions of 2020 and don't run with current ones: `yfinance` has removed `pdr_override()`, for example.

To revive them, you would also need these files, which aren't in the repo:

- `data/sentiment/auth.txt`: four lines, with a Reddit client ID, client secret, user agent and subreddit
- `data/sentiment/words_blacklist.txt`: words that aren't tickers, one on each line
- `data/email_auth.txt`: an email address and its password on two lines, for the Gmail alerts in `email_alerts.py`
- `data/log/`: an empty folder for the logs

The repo also has some earlier experiments with share prices, such as `stock_screener.py` and `simulator.py`.

Nothing here is financial advice.

## Licence

[MIT](LICENSE)
