"""Loading, cleaning, splitting and the preprocessing step of the model pipeline."""
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from feature_engineering import add_features

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "predictive_maintenance.csv"
TARGET = "Machine failure"
ID_COLS = ["UDI", "Product ID"]
# Failure-mode flags describe HOW a machine failed. Using them would leak the answer.
LEAK_COLS = ["TWF", "HDF", "PWF", "OSF", "RNF"]
CATEGORICAL = ["Type"]


def load_data(path=DATA_PATH) -> pd.DataFrame:
    return pd.read_csv(path, encoding="utf-8-sig")


def prepare(df: pd.DataFrame):
    df = df.drop_duplicates()
    df = df.drop(columns=ID_COLS + LEAK_COLS, errors="ignore")
    df = df.dropna(subset=[TARGET])
    X = add_features(df.drop(columns=[TARGET]))
    y = df[TARGET].astype(int)
    return X, y


def split(X, y):
    return train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)


def build_preprocessor(X: pd.DataFrame) -> ColumnTransformer:
    """Imputes and scales inside the pipeline, so it learns from training folds only."""
    from sklearn.impute import SimpleImputer
    from sklearn.pipeline import make_pipeline

    numeric = [c for c in X.columns if c not in CATEGORICAL]
    return ColumnTransformer([
        ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), numeric),
        ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL),
    ])
