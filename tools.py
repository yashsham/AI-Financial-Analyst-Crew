# tools.py

from crewai.tools import tool
import yfinance as yf

@tool("Stock Data Tool")
def get_stock_data_tool(ticker: str) -> str:
    """
    Fetches the last year of daily stock price data for a given ticker.
    - ticker: The stock symbol (e.g., 'TSLA' for Tesla).
    """
    stock = yf.Ticker(ticker)
    hist = stock.history(period="1y")
    return hist.to_json()

# tools.py

import pandas as pd
from io import StringIO # Add this import

# (The get_stock_data_tool function stays the same)
# ...

@tool("Simple Moving Average Tool")
def calculate_sma_tool(json_data: str) -> str:
    """
    Calculates the 50-day simple moving average (SMA) from stock data.
    - json_data: A JSON string of the stock's historical data.
    """
    try:
        # Use StringIO to handle the data safely
        data_io = StringIO(json_data)
        df = pd.read_json(data_io)

        # Check for the price column, with 'Open' as a fallback
        if 'Close' in df.columns:
            price_column = 'Close'
        elif 'Open' in df.columns:
            price_column = 'Open'
        else:
            return "Error: Could not find a 'Close' or 'Open' column in the data."

        # Calculate the SMA on the correct column
        df['SMA_50'] = df[price_column].rolling(window=50).mean()
        
        return df.tail(10).to_json()
    except Exception as e:
        return f"An error occurred: {str(e)}"