# utils.py
import pandas as pd

def load_features(path: str):
    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"])
    return df
