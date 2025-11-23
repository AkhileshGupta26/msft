## Microsoft Stock Insights

### Overview
This project fetches 5 years of Microsoft (MSFT) stock data, engineers predictive time-series features (moving averages, returns, volatility), trains a classification model to estimate next-day price direction, and exports CSVs ready for visualization in PowerBI.

Project layout

```
msft-stock-insights/
├── data/                      # raw CSVs (created by fetch script)
├── outputs/                   # feature and prediction CSVs and model
├── src/
│   ├── fetch_data.py
│   ├── prepare_data.py
│   ├── predict_trend.py
│   └── utils.py
├── requirements.txt
└── README.md
```

### Quickstart (Windows PowerShell)

1. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies

```powershell
pip install -r requirements.txt
```

3. Fetch data (creates `data/msft.csv`)

```powershell
python .\src\fetch_data.py
```

4. Prepare features (creates `outputs/msft_features.csv`)

```powershell
python .\src\prepare_data.py
```

5. Train model and save it

```powershell
python .\src\predict_trend.py --train
```

6. Generate predictions CSV (`outputs/msft_predictions.csv`)

```powershell
python .\src\predict_trend.py --predict
```

Notes
- The scripts write to `data/` and `outputs/` under the project root.
- `outputs/msft_features.csv` is the main features file used for modeling and BI.

### Streamlit UI (Modern, Interactive)

You can run a modern interactive UI locally using Streamlit. It provides controls to run pipeline steps and interactive charts.

1. Install the Streamlit extras (already added to `requirements.txt`):

```powershell
pip install -r requirements.txt
```

2. Start the app from the project root:

```powershell
streamlit run .\src\app.py
```

The sidebar includes buttons to `Fetch Data`, `Prepare Features`, `Train Model`, and `Generate Predictions` — each button runs the corresponding script and updates the CSV outputs used by the visualizations. Use the view options to toggle moving averages and volume, and to select how many rows to display.

If you'd like, I can also wire up a CI workflow to run the pipeline automatically or create a small Dockerfile for easy deployment.

### PowerBI Dashboard Guidance

- Data sources: Use `outputs/msft_features.csv` and `outputs/msft_predictions.csv` as CSV data sources in PowerBI.
- Suggested visuals:
  - Line chart: `Date` vs `Close` (overlay `MA_50`, `MA_200` as additional lines).
  - Area/line chart for `Volume` (secondary axis for scale if desired).
  - Scatter/line: `Date` vs `Pred_Prob` (color by `Pred_Class`) to show confidence over time.
  - Table: `Date`, `Close`, `Pred_Class`, `Pred_Prob` for details and filtering.
  - Slicers: Date range, `Pred_Class` (Up/Down) to filter visuals interactively.
- Refresh: To refresh data, re-run the pipeline scripts, then in PowerBI use "Refresh" to pull the updated CSVs.

### Extending the project
- Add more features (momentum, RSI, MACD, external macro features).
- Explore alternative models or a time-series forecasting approach (ARIMA, Prophet).
- Add unit tests and a CI workflow to validate reproducibility.

If you'd like, I can commit these files, add a small unit test, or wire up a simple PowerBI template example. Tell me what you'd like next.
