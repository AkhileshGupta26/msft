"""prepare_data.py
Loads raw CSV, computes time-series features (MAs, returns), and saves msft_features.csv
Usage: python src/prepare_data.py
"""
import os
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(ROOT, "data")
OUT_DIR = os.path.join(ROOT, "outputs")
os.makedirs(OUT_DIR, exist_ok=True)

INFILE = os.path.join(DATA_DIR, "msft.csv")
OUTFILE = os.path.join(OUT_DIR, "msft_features.csv")

def prepare(infile: str = INFILE, outfile: str = OUTFILE):
    df = pd.read_csv(infile)
    df["Date"] = pd.to_datetime(df["Date"], utc=True)
    df = df.sort_values("Date").reset_index(drop=True)

    # Feature engineering
    df["Close_prev"] = df["Close"].shift(1)
    df["Daily_Return"] = df["Close"].pct_change()
    df["MA_50"] = df["Close"].rolling(50, min_periods=1).mean()
    df["MA_200"] = df["Close"].rolling(200, min_periods=1).mean()
    df["Vol_20"] = df["Daily_Return"].rolling(20, min_periods=1).std()

    # Target label
    df["Close_next"] = df["Close"].shift(-1)
    df["Trend"] = (df["Close_next"] > df["Close"]).astype(int)

    df = df.dropna(subset=["Trend"])  # remove last row with no target

    # Selected modeling/BI columns
    selected_cols = [
        "Date", "Open", "High", "Low", "Close", "Volume",
        "Daily_Return", "MA_50", "MA_200", "Vol_20", "Trend"
    ]
    df_out = df[selected_cols].copy()
    df_out.to_csv(outfile, index=False)
    print(f"Saved feature file to {outfile}")
    return outfile

if __name__ == "__main__":
    prepare()
