class StockNotFoundError(Exception):
  def __init__(self, symbol):
    super().__init__(f"Stock '{symbol}' was not found.")

class StockAlreadyTrackedError(Exception):
  def __init__(self, symbol):
    super().__init__(f"Stock '{symbol}' is already being tracked.")