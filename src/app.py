"""Streamlit app for Microsoft Stock Insights
Run with:
  streamlit run src/app.py

Features:
- Buttons to run pipeline steps (fetch, prepare, train, predict).
- Interactive charts for Close price, moving averages, volume, and prediction confidence.
"""
from pathlib import Path
import subprocess
import sys
import pandas as pd
import streamlit as st
import plotly.express as px
import os

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "outputs"
FEATURES_CSV = OUT_DIR / "msft_features.csv"
PRED_CSV = OUT_DIR / "msft_predictions.csv"

st.set_page_config(page_title="MSFT Stock Insights", layout="wide")

st.sidebar.title("Pipeline")
period = st.sidebar.text_input("Fetch period (yfinance)", value="5y")

if st.sidebar.button("Fetch Data"):
    st.sidebar.info("Running fetch_data.py — this may take a few seconds")
    subprocess.run([sys.executable, str(ROOT / "src" / "fetch_data.py"), period], cwd=str(ROOT))
    st.sidebar.success("Fetched data")

if st.sidebar.button("Prepare Features"):
    subprocess.run([sys.executable, str(ROOT / "src" / "prepare_data.py")], cwd=str(ROOT))
    st.sidebar.success("Prepared features")

if st.sidebar.button("Train Model"):
    subprocess.run([sys.executable, str(ROOT / "src" / "predict_trend.py"), "--train"], cwd=str(ROOT))
    st.sidebar.success("Model trained")

if st.sidebar.button("Generate Predictions"):
    subprocess.run([sys.executable, str(ROOT / "src" / "predict_trend.py"), "--predict"], cwd=str(ROOT))
    st.sidebar.success("Predictions generated")

st.sidebar.markdown("---")
st.sidebar.title("View Options")
show_ma = st.sidebar.checkbox("Show moving averages", value=True)
show_volume = st.sidebar.checkbox("Show volume", value=True)
rows = st.sidebar.slider("Show last N rows in table", min_value=5, max_value=200, value=50)

st.title("Microsoft (MSFT) Stock Insights")

col1, col2 = st.columns([3, 1])

if FEATURES_CSV.exists():
    df = pd.read_csv(FEATURES_CSV)
    df["Date"] = pd.to_datetime(df["Date"], utc=True)
    df = df.sort_values("Date")

    with col1:
        fig = px.line(df, x="Date", y="Close", title="MSFT Close Price")
        if show_ma and "MA_50" in df.columns:
            fig.add_scatter(x=df["Date"], y=df["MA_50"], mode="lines", name="MA_50")
        if show_ma and "MA_200" in df.columns:
            fig.add_scatter(x=df["Date"], y=df["MA_200"], mode="lines", name="MA_200")
        st.plotly_chart(fig, use_container_width=True)

        if PRED_CSV.exists():
            preds = pd.read_csv(PRED_CSV)
            preds["Date"] = pd.to_datetime(preds["Date"], utc=True)
            fig2 = px.line(preds, x="Date", y="Pred_Prob", title="Prediction Probability (Up)")
            st.plotly_chart(fig2, use_container_width=True)

    with col2:
        st.subheader("Latest stats")
        latest = df.iloc[-1]
        st.metric("Close", f"${latest.Close:.2f}")
        st.metric("Daily Return", f"{latest.Daily_Return:.4f}")
        st.metric("Vol(20)", f"{latest.Vol_20:.4f}")

    if show_volume:
        vol_fig = px.bar(df, x="Date", y="Volume", title="Volume")
        st.plotly_chart(vol_fig, use_container_width=True)

    st.markdown("---")
    st.subheader("Data table")
    if PRED_CSV.exists():
        merged = pd.read_csv(PRED_CSV)
        merged["Date"] = pd.to_datetime(merged["Date"], utc=True)
        display_df = merged.sort_values("Date", ascending=False).head(rows)
        st.dataframe(display_df)
    else:
        display_df = df.sort_values("Date", ascending=False).head(rows)
        st.dataframe(display_df)

else:
    st.warning("No features file found. Run 'Prepare Features' after fetching data.")
