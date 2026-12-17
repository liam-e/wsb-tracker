# WSB Tracker

A project to scrape and display ticker mentions and sentiment from the internet forum *WallStreetBets*, as well as perform various other financial data analysis.

This project originally started as a group of various python files dealing with the analyze, screen, and display stock ticker data. I then became interested in the prospect of measuring the popularity and attitude of certain stock tickers mentioned online.

My program collects recent posts using the python library `praw`, and finds every mention of a stock ticker in each post. It then measures the sentiment of the corresponding post using `nltk`, and records and displays the number of mentions and the average sentiment of each ticker in a graph format, along with the stock price and movement of the ticker. The program was set up to run on a webserver, where the website was also displayed.

The website was operational during the [GameStop short squeeze](https://en.wikipedia.org/wiki/GameStop_short_squeeze). It is not currently running as I have since changed VPS providers and have not migrated it.

## Running

Needs Python 3 with `praw`, `nltk`, `pandas`, `numpy`, `matplotlib`, `mplfinance`, `yfinance`,
`pandas-datareader`, `requests`, `beautifulsoup4`, `python-dateutil` and `markdown`.

Credentials are read from files that are not in the repo:

- `data/sentiment/auth.txt`: four lines: Reddit client ID, client secret, user agent and
  subreddit.
- `data/email_auth.txt`: email address and password for the Gmail alerts in `email_alerts.py`.

Run the steps from the project folder:

```sh
python3 sentiment_words.py    # collect posts, count ticker mentions, score sentiment
python3 sentiment_charts.py   # chart mentions and sentiment against price
python3 daily_charts.py       # daily OHLC charts
python3 generate_html.py      # write the pages under public_html/finance/
python3 -m unittest test_finance
```

Serve `public_html/` with a web server to view the site.

## Known issues

- `email_alerts.py` reads the password from the same line as the email address (`lines[0]`), so
  email alerts fail until that is changed to `lines[1]`.
