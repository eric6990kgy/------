import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

class MarketDataFetcher:
    def __init__(self):
        # Default assets to track
        self.tickers = {
            "S&P 500": "^GSPC",
            "Bitcoin": "BTC-USD",
            "Gold": "GC=F",
            "Tesla": "TSLA",
            "DJT": "DJT" # Trump Media & Technology Group
        }

    def get_current_price(self, symbol_key):
        """Get real-time (or delayed) price for a specific asset key."""
        ticker_symbol = self.tickers.get(symbol_key, symbol_key)
        ticker = yf.Ticker(ticker_symbol)
        
        # Fast way to get current price data
        try:
            print(f"Fetching data for {ticker_symbol}...")
            todays_data = ticker.history(period='1d')
            if not todays_data.empty:
                return todays_data['Close'].iloc[-1]
            return None
        except Exception as e:
            print(f"Error fetching price for {symbol_key}: {e}")
            return None

    def get_market_summary(self):
        """Get a summary of all tracked assets."""
        summary = {}
        for name, symbol in self.tickers.items():
            price = self.get_current_price(symbol)
            summary[name] = price
        return summary

    def check_impact_window(self, post_time, window_hours=4):
        """
        Fetch data for a specific window after a post to measure impact.
        This is for historical analysis or monitoring.
        """
        # Note: yfinance free API has limitations on intraday data granularity for older dates.
        # For recent data (last 60 days), we can get 1h or smaller intervals.
        pass 
