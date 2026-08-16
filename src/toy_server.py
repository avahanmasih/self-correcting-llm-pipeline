from mcp.server.fastmcp import FastMCP

# Create the server
mcp = FastMCP("ToyServer")

# Define one fake tool
@mcp.tool()
def get_stock_price(ticker: str) -> str:
    """Get the current stock price for a given ticker symbol."""
    # Fake data for now — this is just to prove the plumbing works
    fake_prices = {
        "AAPL": "$227.50",
        "GOOG": "$168.20",
        "TSLA": "$412.80"
    }
    price = fake_prices.get(ticker.upper(), "$100.00 (unknown ticker, default value)")
    return f"{ticker.upper()} is currently trading at {price}"

if __name__ == "__main__":
    mcp.run()