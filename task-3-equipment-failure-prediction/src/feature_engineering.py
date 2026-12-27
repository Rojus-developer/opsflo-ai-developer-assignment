"""Row-wise features built from sensor readings only, so they cannot leak the target."""
import numpy as np
import pandas as pd


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # A small gap between process and air temperature suggests poor heat dissipation.
    df["temperature_difference"] = df["Process temperature [K]"] - df["Air temperature [K]"]
    # Mechanical power (W) = torque x angular speed. Very low or high power is abnormal.
    df["power_W"] = df["Torque [Nm]"] * df["Rotational speed [rpm]"] * 2 * np.pi / 60
    # A worn tool under high torque is under more strain than either value shows alone.
    df["wear_torque"] = df["Tool wear [min]"] * df["Torque [Nm]"]
    return df
