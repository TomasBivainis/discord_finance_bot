# Discord Finance Bot

This is a bot meant to provide economics/finance relevant information in your discord server.

## How to start

1. Clone the repository
2. Install all of the dependencies by running `pip install -r requirements.txt`
3. Create a `.env` file by following the given example (`.env.example`)
4. Start the bot by running `python3 main.py`

## Future Improvements

- Send tracked stock prices daily (2 times: opening and closing).
- Send short summaries of daily news.
- Send messages when stock prices cross some strike price.

## Current

- Round the stock price
- Get the actual currency
- Add feature to remove a stock from being tracked
- Fix the copy paste of `filepath` in file_utils
