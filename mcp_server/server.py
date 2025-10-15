# mcp_server/server.py

from fastmcp import FastMCP
from crewai.tools import tool
import yfinance as yf

# 1. Create an instance of the MCP server
mcp = FastMCP("financial_analyst_mcp")

# 2. Define our first tool using the @tool decorator
@tool("Stock Data Tool")
def get_stock_data_tool(ticker: str) -> str:
    """
    Fetches the last year of daily stock price data for a given ticker.
    - ticker: The stock symbol (e.g., 'TSLA' for Tesla).
    """
    stock = yf.Ticker(ticker)
    # Get historical market data for the last year
    hist = stock.history(period="1y")
    
    # Return the data as a string so the agent can read it
    return hist.to_json()

# 3. Add a line to make the server runnable (for later)
if __name__ == "__main__":
    mcp.run(transport="stdio")