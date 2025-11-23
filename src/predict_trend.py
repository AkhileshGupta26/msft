"""predict_trend.py
Trains a model to predict the next-day price trend and exports predictions.
Usage:
    python src/predict_trend.py --train
    python src/predict_trend.py --predict
"""
import os
import argparse
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib

ROOT = os.path.dirname(os.path.dirname(__file__))
OUT_DIR = os.path.join(ROOT, "outputs")
os.makedirs(OUT_DIR, exist_ok=True)
MODEL_PATH = os.path.join(OUT_DIR, "rf_model.joblib")
FEATURES_PATH = os.path.join(OUT_DIR, "msft_features.csv")
PRED_PATH = os.path.join(OUT_DIR, "msft_predictions.csv")

FEATURE_COLS = ["Daily_Return", "MA_50", "MA_200", "Vol_20", "Volume"]
TARGET_COL = "Trend"

def train_model():
    df = pd.read_csv(FEATURES_PATH).dropna()
    X = df[FEATURE_COLS]
    y = df[TARGET_COL]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=False
    )

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    accuracy = accuracy_score(y_test, preds)
    print(f"Test accuracy: {accuracy:.4f}")
    print("Classification Report:\n", classification_report(y_test, preds))

    joblib.dump(model, MODEL_PATH)
    print(f"Model saved at {MODEL_PATH}")
    return model

def predict_next_day():
    df = pd.read_csv(FEATURES_PATH)
    model = joblib.load(MODEL_PATH)

    X = df[FEATURE_COLS]
    df["Pred_Prob"] = model.predict_proba(X)[:, 1]
    df["Pred_Class"] = model.predict(X)

    out_df = df[["Date", "Close", "Pred_Prob", "Pred_Class"]]
    out_df.to_csv(PRED_PATH, index=False)

    print(f"Predictions saved to {PRED_PATH}")
    return PRED_PATH

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--train", action="store_true")
    parser.add_argument("--predict", action="store_true")
    args = parser.parse_args()

    if args.train:
        train_model()
    if args.predict:
        predict_next_day()
    if not (args.train or args.predict):
        print("Use --train to train the model, or --predict to generate prediction CSV.")
