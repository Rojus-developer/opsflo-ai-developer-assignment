"""Predict failures for new readings: python src/predict.py [input.csv]"""
import sys
from pathlib import Path

import joblib
import pandas as pd

from feature_engineering import add_features
from preprocessing import ROOT

MODEL_PATH = ROOT / "models" / "trained_model.pkl"
NUMERIC = ["Air temperature [K]", "Process temperature [K]", "Rotational speed [rpm]",
           "Torque [Nm]", "Tool wear [min]"]
TYPES = {"L", "M", "H"}


def check_row(row) -> str:
    """Return a description of what is wrong with a row, or an empty string."""
    if row["Type"] not in TYPES:
        return "Type must be L, M or H"
    for col in NUMERIC:
        value = pd.to_numeric(row[col], errors="coerce")
        if pd.isna(value):
            return f"{col} is missing or not a number"
        if value < 0:
            return f"{col} cannot be negative"
    return ""


def predict(df: pd.DataFrame, model) -> pd.DataFrame:
    missing = [c for c in ["Type", *NUMERIC] if c not in df.columns]
    if missing:
        raise ValueError(f"Input is missing columns: {missing}")
    result = df.copy()
    result["error"] = df.apply(check_row, axis=1)
    result["failure_probability"] = float("nan")
    result["prediction"] = "Rejected"
    valid = result["error"] == ""
    if valid.any():
        X = df.loc[valid, ["Type", *NUMERIC]].copy()
        X[NUMERIC] = X[NUMERIC].apply(pd.to_numeric)
        proba = model.predict_proba(add_features(X))[:, 1]
        result.loc[valid, "failure_probability"] = proba.round(3)
        result.loc[valid, "prediction"] = ["Failure" if p >= 0.5 else "No failure" for p in proba]
    return result


def main():
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "sample_inputs" / "samples.csv"
    if not MODEL_PATH.exists():
        sys.exit("No trained model found. Run: python src/train.py")
    result = predict(pd.read_csv(source), joblib.load(MODEL_PATH))
    target = ROOT / "sample_outputs" / "predictions.csv"
    target.parent.mkdir(exist_ok=True)
    result.to_csv(target, index=False)
    print(result[["case", "failure_probability", "prediction", "error"]
                 if "case" in result else result.columns].to_string(index=False))
    print(f"\nSaved to {target}")


if __name__ == "__main__":
    main()
