"""fetch_data.py
Fetches MSFT historical stock data and saves it to data/msft.csv
Usage: python src/fetch_data.py
"""
import os
import yfinance as yf
import pandas as pd

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
os.makedirs(DATA_DIR, exist_ok=True)

def fetch_msft(period: str = "5y", filename: str = "msft.csv"):
    """Fetch historical MSFT data and save it as a CSV file."""
    print(f"Fetching MSFT data for period={period}...")
    ticker = yf.Ticker("MSFT")
    df = ticker.history(period=period)
    if df.empty:
        raise RuntimeError("No data returned from yfinance. Check your connection or ticker symbol.")

    df = df.reset_index()
    output_path = os.path.join(DATA_DIR, filename)
    df.to_csv(output_path, index=False)
    print(f"Saved raw data to {output_path}")
    return output_path

if __name__ == "__main__":
    import sys
    period = sys.argv[1] if len(sys.argv) > 1 else "5y"
    fetch_msft(period=period)
