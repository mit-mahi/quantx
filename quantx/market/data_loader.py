import yfinance as yf
import numpy as np


class MarketData:
    """
    Handles fetching and preprocessing of financial market data.
    """

    def __init__(self, ticker: str):
        self.ticker = ticker.upper()
        self.data = None


    def fetch_data(self, start: str, end: str):
        """
        Downloads historical price data.
        """

        self.data = yf.download(
            self.ticker,
            start=start,
            end=end,
            progress=False
        )

        self.data.dropna(inplace=True)

        return self.data


    def daily_returns(self):
        """
        Computes daily percentage returns.
        """

        return self.data["Close"].pct_change().dropna()


    def annualized_volatility(self):
        """
        Converts daily volatility to yearly volatility.
        """

        returns = self.daily_returns()

        return (returns.std() * np.sqrt(252)).item()


    def annualized_return(self):
        """
        Converts average daily return to yearly return.
        """

        returns = self.daily_returns()

        return (returns.mean() * 252).item()


    def current_price(self):
        """
        Returns latest closing price.
        """

        return self.data["Close"].iloc[-1].item()
