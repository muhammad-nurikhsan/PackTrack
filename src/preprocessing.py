"""Preprocessing and feature engineering helpers for PackTrack.

Defines feature constants aligned with ``models/metadata.json`` and provides
helper functions to validate raw shipment inputs, compute ``Cost_per_gram``,
and return an 11-column ``pandas.DataFrame`` ready for trained ``.joblib``
pipelines.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

import pandas as pd

DEFAULT_METADATA_PATH = Path(__file__).resolve().parent.parent / "models" / "metadata.json"

TARGET_COLUMN = "Reached.on.Time_Y.N"
TARGET_LABELS: dict[int, str] = {
    0: "Paket tiba tepat waktu",
    1: "Paket terlambat",
}

RAW_FEATURE_COLUMNS: tuple[str, ...] = (
    "Warehouse_block",
    "Mode_of_Shipment",
    "Customer_care_calls",
    "Customer_rating",
    "Cost_of_the_Product",
    "Prior_purchases",
    "Product_importance",
    "Gender",
    "Discount_offered",
    "Weight_in_gms",
)

FEATURE_COLUMNS: tuple[str, ...] = (
    *RAW_FEATURE_COLUMNS,
    "Cost_per_gram",
)

NUMERIC_FEATURES: tuple[str, ...] = (
    "Customer_care_calls",
    "Customer_rating",
    "Cost_of_the_Product",
    "Prior_purchases",
    "Discount_offered",
    "Weight_in_gms",
    "Cost_per_gram",
)

CATEGORICAL_FEATURES: tuple[str, ...] = (
    "Warehouse_block",
    "Mode_of_Shipment",
    "Product_importance",
    "Gender",
)

CATEGORICAL_CHOICES: dict[str, tuple[str, ...]] = {
    "Warehouse_block": ("A", "B", "C", "D", "F"),
    "Mode_of_Shipment": ("Flight", "Ship", "Road"),
    "Product_importance": ("low", "medium", "high"),
    "Gender": ("F", "M"),
}

_RAW_NUMERIC_FEATURES: tuple[str, ...] = tuple(
    col for col in NUMERIC_FEATURES if col != "Cost_per_gram"
)


def load_metadata(metadata_path: str | Path = DEFAULT_METADATA_PATH) -> dict[str, Any]:
    """Load training and feature metadata from ``models/metadata.json``."""
    path = Path(metadata_path)
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def compute_cost_per_gram(cost_of_product: float, weight_in_gms: float) -> float:
    """Compute ``Cost_per_gram = Cost_of_the_Product / Weight_in_gms``.

    Raises:
        ValueError: If ``weight_in_gms`` is not strictly greater than 0.
    """
    cost = float(cost_of_product)
    weight = float(weight_in_gms)
    if weight <= 0:
        raise ValueError("Weight_in_gms harus lebih besar dari 0.")
    return cost / weight


def prepare_input_dataframe(data: Mapping[str, Any] | pd.DataFrame) -> pd.DataFrame:
    """Validate raw input and build an 11-column DataFrame for model inference.

    Accepts either a single record dictionary (e.g., from a Streamlit form) or a
    ``pandas.DataFrame`` with one or more rows. Drops ``ID`` and the target
    column if present, validates required columns, checks categorical values
    case-sensitively, verifies ``Weight_in_gms > 0``, and computes
    ``Cost_per_gram``.

    Args:
        data: Single-row mapping or DataFrame containing the 10 raw features.

    Returns:
        A ``pandas.DataFrame`` with columns ordered exactly as ``FEATURE_COLUMNS``.

    Raises:
        TypeError: If ``data`` is neither a ``Mapping`` nor a ``DataFrame``.
        ValueError: If required columns are missing, numeric values are invalid,
            ``Weight_in_gms <= 0``, or categorical values are outside
            ``CATEGORICAL_CHOICES``.
    """
    if isinstance(data, pd.DataFrame):
        df = data.copy()
    elif isinstance(data, Mapping):
        df = pd.DataFrame([dict(data)])
    else:
        raise TypeError("data harus berupa dict/Mapping atau pandas.DataFrame.")

    if df.empty:
        raise ValueError("Input DataFrame tidak boleh kosong.")

    df = df.drop(columns=["ID", TARGET_COLUMN], errors="ignore")

    missing_columns = [col for col in RAW_FEATURE_COLUMNS if col not in df.columns]
    if missing_columns:
        raise ValueError(f"Kolom input tidak lengkap, kurang: {missing_columns}")

    for col in _RAW_NUMERIC_FEATURES:
        numeric_series = pd.to_numeric(df[col], errors="coerce")
        if numeric_series.isna().any():
            raise ValueError(f"Kolom numerik '{col}' mengandung nilai tidak valid atau kosong.")
        df[col] = numeric_series

    if (df["Weight_in_gms"] <= 0).any():
        raise ValueError("Weight_in_gms harus lebih besar dari 0.")

    for col, allowed_values in CATEGORICAL_CHOICES.items():
        if df[col].isna().any():
            raise ValueError(f"Kolom kategorikal '{col}' tidak boleh kosong.")
        invalid_values = sorted(set(df[col].astype(str)) - set(allowed_values))
        if invalid_values:
            raise ValueError(
                f"Nilai tidak valid pada '{col}': {invalid_values}. "
                f"Pilihan yang diperbolehkan (case-sensitive): {list(allowed_values)}"
            )
        df[col] = df[col].astype(str)

    df["Cost_per_gram"] = df["Cost_of_the_Product"] / df["Weight_in_gms"]

    return df.loc[:, list(FEATURE_COLUMNS)].copy()
