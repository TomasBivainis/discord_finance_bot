import yfinance as yf
import file_utils
import Errors
from dotenv import load_dotenv
import os

load_dotenv()

FILEPATH = os.getenv("DATA_PATH")

def get_stock_price(symbol: str):
  ticker = yf.Ticker(symbol)
  data = ticker.history(period="1d")
  
  if data.empty:
    return None
  
  return data['Close'][0]

def check_if_stock_exists(symbol: str):
  ticker = yf.Ticker(symbol)
  data = ticker.history(period="1d")
  
  return not data.empty


def track_stock(symbol: str):
  if not check_if_stock_exists(symbol):
    raise Errors.StockNotFoundError(symbol)
  
  stocks = file_utils.read_json(FILEPATH)
  
  if stocks == None:
    stocks = []
  
  for stock in stocks:
    if stock == symbol:
      raise Errors.StockAlreadyTrackedError(symbol)
  
  stocks.append(symbol)
  
  file_utils.write_json(FILEPATH, stocks)

def untrack_stock(symbol: str):
  stocks = file_utils.read_json(FILEPATH)
  
  try:
    index = stocks.index(symbol)
    stocks.pop(index)
  except Exception:
    raise Exception("Stock is not being tracked.")
  
  file_utils.write_json(FILEPATH, stocks)

def get_stock_currency(symbol: str):
  symbol = "AAPL"
  ticker = yf.Ticker(symbol)

  return ticker.fast_info["currency"]

def get_tracked_stock_prices(): 
  stocks = file_utils.read_json(FILEPATH)
  
  stock_prices = {}
  
  for stock in stocks:
    stock_prices[stock] = f'{round(get_stock_price(stock), 2)} {get_stock_currency(stock)}'
  
  return stock_prices
  
def get_tracked_stock_list():
  stocks = file_utils.read_json(FILEPATH)
  
  return stocks

if __name__ == "__main__":
  stocks = ["AVGO", "LULU"]
  
  for stock in stocks:
    print(check_if_stock_exists(stock))
  
