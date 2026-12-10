"""Model loading, artifact access, batch scanning, and What-If simulation helpers.

Provides pure-Python utilities (independent of Streamlit) to load the dataset,
trained ``.joblib`` pipelines, evaluation tables, visualization asset paths,
reproduce test-split predictions for interactive ROC/PR/Threshold analysis,
diagnose shipment risk drivers, run What-If route/discount simulations, and
execute vectorized batch manifest predictions.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Mapping

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    confusion_matrix,
    f1_score,
    precision_recall_curve,
    precision_score,
    recall_score,
    roc_auc_score,
    roc_curve,
)
from sklearn.model_selection import train_test_split

from src.preprocessing import (
    CATEGORICAL_CHOICES,
    DEFAULT_METADATA_PATH,
    RAW_FEATURE_COLUMNS,
    TARGET_COLUMN,
    TARGET_LABELS,
    load_metadata,
    prepare_input_dataframe,
)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "e-commerce_shipping_data.csv"
MODELS_DIR = PROJECT_ROOT / "models"
ASSETS_DIR = PROJECT_ROOT / "laporan" / "assets"

METRICS_PATH = MODELS_DIR / "metrics_tuned.csv"
CV_SUMMARY_PATH = MODELS_DIR / "cv_search_summary.csv"
FEATURE_IMPORTANCE_PATH = MODELS_DIR / "feature_importance.csv"

DEFAULT_MODEL_NAME = "Random Forest Tuned"

MODEL_FILES: dict[str, Path] = {
    "Random Forest Tuned": MODELS_DIR / "random_forest_tuned_pipeline.joblib",
    "SVM Tuned": MODELS_DIR / "svm_tuned_pipeline.joblib",
    "Decision Tree Tuned": MODELS_DIR / "decision_tree_tuned_pipeline.joblib",
}

MODEL_DESCRIPTIONS: dict[str, str] = {
    "Random Forest Tuned": (
        "Model utama (Ensemble Bagging, 414 trees). Stabil terhadap varians, "
        "menyediakan Feature Importance, dan unggul Recall dibanding SVM."
    ),
    "SVM Tuned": (
        "Model pembanding (Linear Kernel, C=0.1153). Mencapai Accuracy, Precision, "
        "F1-score, dan ROC-AUC tertinggi pada 2.200 data uji."
    ),
    "Decision Tree Tuned": (
        "Model pembanding tunggal (criterion='log_loss'). Mencapai Recall kelas "
        "terlambat tertinggi (66,64%), namun dengan False Positive terbanyak."
    ),
}

EDA_ASSETS: dict[str, Path] = {
    "target_distribution": ASSETS_DIR / "target_distribution.png",
    "categorical_distributions": ASSETS_DIR / "categorical_distributions.png",
    "categorical_delay_rates": ASSETS_DIR / "categorical_delay_rates.png",
    "numeric_distributions": ASSETS_DIR / "numeric_distributions.png",
    "correlation_heatmap": ASSETS_DIR / "correlation_heatmap.png",
}

EVAL_ASSETS: dict[str, Path] = {
    "confusion_matrix": ASSETS_DIR / "confusion_matrix_tuned.png",
    "roc_curve": ASSETS_DIR / "roc_curve_tuned.png",
    "feature_importance": ASSETS_DIR / "feature_importance.png",
}

FEATURE_INPUT_RANGES: dict[str, dict[str, int]] = {
    "Customer_care_calls": {"min": 1, "max": 10, "default": 4},
    "Customer_rating": {"min": 1, "max": 5, "default": 3},
    "Cost_of_the_Product": {"min": 50, "max": 500, "default": 214},
    "Prior_purchases": {"min": 1, "max": 15, "default": 3},
    "Discount_offered": {"min": 0, "max": 70, "default": 7},
    "Weight_in_gms": {"min": 100, "max": 10000, "default": 4149},
}

DEMO_PRESETS: dict[str, dict[str, Any]] = {
    "Risiko Tinggi (Potensi Terlambat)": {
        "Warehouse_block": "F",
        "Mode_of_Shipment": "Ship",
        "Customer_care_calls": 4,
        "Customer_rating": 2,
        "Cost_of_the_Product": 220,
        "Prior_purchases": 3,
        "Product_importance": "low",
        "Gender": "F",
        "Discount_offered": 45,
        "Weight_in_gms": 1500,
    },
    "Risiko Rendah (Tepat Waktu)": {
        "Warehouse_block": "B",
        "Mode_of_Shipment": "Road",
        "Customer_care_calls": 6,
        "Customer_rating": 4,
        "Cost_of_the_Product": 280,
        "Prior_purchases": 6,
        "Product_importance": "medium",
        "Gender": "F",
        "Discount_offered": 1,
        "Weight_in_gms": 5800,
    },
    "Kasus Pembanding (Beda Prediksi Antar Model)": {
        "Warehouse_block": "A",
        "Mode_of_Shipment": "Flight",
        "Customer_care_calls": 6,
        "Customer_rating": 5,
        "Cost_of_the_Product": 260,
        "Prior_purchases": 5,
        "Product_importance": "low",
        "Gender": "M",
        "Discount_offered": 2,
        "Weight_in_gms": 5500,
    },
}


@dataclass(frozen=True)
class PredictionResult:
    """Structured prediction output for a single shipment and model."""

    model_name: str
    predicted_class: int
    predicted_label: str
    delay_probability: float
    ontime_probability: float
    risk_level: str
    cost_per_gram: float
    threshold_used: float | None = None

    def to_dict(self) -> dict[str, Any]:
        """Return a plain dictionary representation."""
        return asdict(self)


def get_available_models() -> list[str]:
    """Return canonical list of supported model names."""
    return list(MODEL_FILES.keys())


def _require_file(path: Path, label: str) -> Path:
    if not path.exists():
        raise FileNotFoundError(f"File {label} tidak ditemukan di: {path}")
    return path


def load_dataset(path: str | Path = DATA_PATH) -> pd.DataFrame:
    """Load the raw e-commerce shipping dataset."""
    csv_path = _require_file(Path(path), "dataset")
    return pd.read_csv(csv_path)


def load_project_metadata(path: str | Path = DEFAULT_METADATA_PATH) -> dict[str, Any]:
    """Load ``models/metadata.json``."""
    meta_path = _require_file(Path(path), "metadata")
    return load_metadata(meta_path)


def load_metrics(path: str | Path = METRICS_PATH) -> pd.DataFrame:
    """Load test-set evaluation metrics sorted by F1-score descending."""
    csv_path = _require_file(Path(path), "metrics_tuned.csv")
    df = pd.read_csv(csv_path)
    if "f1_score" in df.columns:
        df = df.sort_values("f1_score", ascending=False).reset_index(drop=True)
    return df


def load_cv_summary(path: str | Path = CV_SUMMARY_PATH) -> pd.DataFrame:
    """Load cross-validation hyperparameter tuning summary."""
    csv_path = _require_file(Path(path), "cv_search_summary.csv")
    return pd.read_csv(csv_path)


def load_feature_importance(path: str | Path = FEATURE_IMPORTANCE_PATH) -> pd.DataFrame:
    """Load Random Forest feature importance scores."""
    csv_path = _require_file(Path(path), "feature_importance.csv")
    df = pd.read_csv(csv_path)
    if "importance" in df.columns:
        df = df.sort_values("importance", ascending=False).reset_index(drop=True)
    return df


def load_model(model_name: str) -> Any:
    """Load a trained scikit-learn Pipeline from ``models/*.joblib``."""
    if model_name not in MODEL_FILES:
        raise ValueError(
            f"Model '{model_name}' tidak dikenali. Pilihan valid: {get_available_models()}"
        )
    model_path = _require_file(MODEL_FILES[model_name], f"model '{model_name}'")
    return joblib.load(model_path)


def get_asset_path(asset_key: str) -> Path:
    """Resolve an EDA or evaluation PNG asset path by key."""
    all_assets = {**EDA_ASSETS, **EVAL_ASSETS}
    if asset_key not in all_assets:
        raise ValueError(
            f"Aset '{asset_key}' tidak dikenali. Pilihan valid: {sorted(all_assets.keys())}"
        )
    return _require_file(all_assets[asset_key], f"aset visualisasi '{asset_key}'")


def classify_risk_level(delay_probability: float) -> str:
    """Map delay probability (0.0-1.0) into a human-readable risk tier."""
    if delay_probability >= 0.70:
        return "Tinggi"
    if delay_probability >= 0.40:
        return "Sedang"
    return "Rendah"


def recommended_action(risk_level: str, predicted_class: int) -> str:
    """Map risk tier and predicted class into an operational recommendation."""
    if risk_level == "Tinggi":
        return "Prioritas Eskalasi & Fast-Track"
    if predicted_class == 1 or risk_level == "Sedang":
        return "Pantau SLA & Notifikasi Kurir"
    return "Pengiriman Reguler Normal"


def _extract_batch_probabilities(pipeline: Any, prepared_df: pd.DataFrame) -> tuple[np.ndarray, np.ndarray]:
    """Return ``(ontime_probs, delay_probs)`` 1-D arrays aligned to ``pipeline.classes_``."""
    probas = pipeline.predict_proba(prepared_df)
    classes = [int(c) for c in pipeline.classes_]
    if 0 not in classes or 1 not in classes:
        raise ValueError(f"Kelas target model tidak sesuai (ditemukan: {classes}).")
    idx_ontime = classes.index(0)
    idx_delay = classes.index(1)
    return probas[:, idx_ontime].astype(float), probas[:, idx_delay].astype(float)


def _predict_prepared(
    model_name: str,
    prepared_df: pd.DataFrame,
    *,
    pipeline: Any | None = None,
    threshold: float | None = None,
) -> PredictionResult:
    """Run inference on an already validated 1-row 11-column DataFrame."""
    loaded_pipeline = pipeline if pipeline is not None else load_model(model_name)
    ontime_arr, delay_arr = _extract_batch_probabilities(loaded_pipeline, prepared_df)
    ontime_prob = float(ontime_arr[0])
    delay_prob = float(delay_arr[0])

    if threshold is None:
        predicted_class = int(loaded_pipeline.predict(prepared_df)[0])
    else:
        predicted_class = 1 if delay_prob >= float(threshold) else 0

    return PredictionResult(
        model_name=model_name,
        predicted_class=predicted_class,
        predicted_label=TARGET_LABELS[predicted_class],
        delay_probability=delay_prob,
        ontime_probability=ontime_prob,
        risk_level=classify_risk_level(delay_prob),
        cost_per_gram=float(prepared_df["Cost_per_gram"].iloc[0]),
        threshold_used=float(threshold) if threshold is not None else None,
    )


def predict_shipment(
    model_name: str,
    raw_input: Mapping[str, Any] | pd.DataFrame,
    *,
    pipeline: Any | None = None,
    threshold: float | None = None,
) -> PredictionResult:
    """Predict shipment delay status and probabilities for a single input record."""
    if threshold is not None and not (0.0 < float(threshold) < 1.0):
        raise ValueError("threshold harus berada di antara 0 dan 1 (eksklusif).")

    prepared_df = prepare_input_dataframe(raw_input)
    if len(prepared_df) != 1:
        raise ValueError("predict_shipment hanya menerima tepat 1 baris input pengiriman.")

    return _predict_prepared(
        model_name=model_name,
        prepared_df=prepared_df,
        pipeline=pipeline,
        threshold=threshold,
    )


def predict_all_models(
    raw_input: Mapping[str, Any] | pd.DataFrame,
    *,
    pipelines: Mapping[str, Any] | None = None,
    threshold: float | None = None,
) -> list[PredictionResult]:
    """Run predictions across all three tuned models for side-by-side comparison."""
    if threshold is not None and not (0.0 < float(threshold) < 1.0):
        raise ValueError("threshold harus berada di antara 0 dan 1 (eksklusif).")

    prepared_df = prepare_input_dataframe(raw_input)
    if len(prepared_df) != 1:
        raise ValueError("predict_all_models hanya menerima tepat 1 baris input pengiriman.")

    results: list[PredictionResult] = []
    for model_name in get_available_models():
        cached_pipe = pipelines.get(model_name) if pipelines is not None else None
        results.append(
            _predict_prepared(
                model_name=model_name,
                prepared_df=prepared_df,
                pipeline=cached_pipe,
                threshold=threshold,
            )
        )
    return results


def diagnose_risk_factors(raw_input: Mapping[str, Any]) -> list[dict[str, str]]:
    """Generate domain-grounded risk diagnostics based on EDA & RF feature importance."""
    prepared = prepare_input_dataframe(raw_input).iloc[0]
    discount = float(prepared["Discount_offered"])
    weight = float(prepared["Weight_in_gms"])
    cpg = float(prepared["Cost_per_gram"])
    calls = int(prepared["Customer_care_calls"])
    importance = str(prepared["Product_importance"])

    diagnostics: list[dict[str, str]] = []

    # 1. Discount_offered (32.0% RF importance)
    if discount > 10:
        diagnostics.append(
            {
                "faktor": f"Diskon Tinggi ({discount:.0f}%)",
                "level": "danger",
                "penjelasan": (
                    "Melewati ambang kritis >10%. Pada data historis (bobot RF 32,0%), "
                    "lonjakan pesanan promo diskon tinggi hampir selalu memicu bottleneck gudang."
                ),
            }
        )
    else:
        diagnostics.append(
            {
                "faktor": f"Diskon Terkendali ({discount:.0f}%)",
                "level": "safe",
                "penjelasan": (
                    "Berada di zona <=10% (non-flash-sale). Risiko penumpukan antrean promo "
                    "relatif jauh lebih rendah."
                ),
            }
        )

    # 2. Weight_in_gms (16.6% RF importance)
    if weight < 2500:
        diagnostics.append(
            {
                "faktor": f"Paket Ringan ({weight:,.0f} g)",
                "level": "warning",
                "penjelasan": (
                    "Paket kecil (<2.500 g, bobot RF 16,6%) cenderung dikonsolidasikan dalam "
                    "batch besar sehingga rentan tertahan di hub sortir."
                ),
            }
        )
    elif weight >= 4000:
        diagnostics.append(
            {
                "faktor": f"Kargo Berat ({weight:,.0f} g)",
                "level": "safe",
                "penjelasan": (
                    "Paket >=4.000 g pada data historis memiliki rasio ketepatan waktu lebih baik "
                    "karena jalur penanganan kargo terjadwal."
                ),
            }
        )
    else:
        diagnostics.append(
            {
                "faktor": f"Berat Menengah ({weight:,.0f} g)",
                "level": "neutral",
                "penjelasan": "Berada di rentang bobot standar 2.500-3.999 g.",
            }
        )

    # 3. Cost_per_gram (16.3% RF importance)
    if cpg >= 0.10:
        diagnostics.append(
            {
                "faktor": f"Densitas Nilai Tinggi (${cpg:.4f}/g)",
                "level": "warning",
                "penjelasan": (
                    "Fitur rekayasa Cost_per_gram (bobot RF 16,3%) tinggi: produk bernilai "
                    "mahal namun ringan memerlukan verifikasi ekstra."
                ),
            }
        )
    else:
        diagnostics.append(
            {
                "faktor": f"Densitas Nilai Normal (${cpg:.4f}/g)",
                "level": "safe",
                "penjelasan": "Rasio harga terhadap berat paket berada pada rentang wajar.",
            }
        )

    # 4. Customer care calls & product importance
    if calls >= 5 or importance == "high":
        diagnostics.append(
            {
                "faktor": f"Sensitivitas Layanan ({calls} panggilan CS, prioritas '{importance}')",
                "level": "warning",
                "penjelasan": (
                    "Frekuensi kontak CS tinggi atau barang prioritas tinggi menuntut "
                    "pemantauan SLA lebih ketat agar tidak memicu komplain."
                ),
            }
        )

    return diagnostics


def simulate_route_alternatives(
    model_name: str,
    raw_input: Mapping[str, Any],
    *,
    pipeline: Any | None = None,
    threshold: float | None = None,
) -> pd.DataFrame:
    """Simulate how switching ``Mode_of_Shipment`` affects delay probability."""
    loaded_pipeline = pipeline if pipeline is not None else load_model(model_name)
    base = dict(raw_input)
    rows: list[dict[str, Any]] = []
    for mode in CATEGORICAL_CHOICES["Mode_of_Shipment"]:
        candidate = {**base, "Mode_of_Shipment": mode}
        res = predict_shipment(
            model_name,
            candidate,
            pipeline=loaded_pipeline,
            threshold=threshold,
        )
        rows.append(
            {
                "Mode_of_Shipment": mode,
                "Status_Prediksi": res.predicted_label,
                "Probabilitas_Terlambat_Pct": round(res.delay_probability * 100, 2),
                "Tingkat_Risiko": res.risk_level,
                "Rekomendasi": recommended_action(res.risk_level, res.predicted_class),
                "Is_Current": mode == str(base.get("Mode_of_Shipment")),
            }
        )
    return pd.DataFrame(rows)


def simulate_discount_sensitivity(
    model_name: str,
    raw_input: Mapping[str, Any],
    *,
    pipeline: Any | None = None,
    discounts: tuple[int, ...] = (0, 3, 6, 9, 10, 11, 15, 20, 30, 45, 60),
) -> pd.DataFrame:
    """Simulate delay probability across a curve of ``Discount_offered`` values."""
    loaded_pipeline = pipeline if pipeline is not None else load_model(model_name)
    base = dict(raw_input)
    batch_records = [{**base, "Discount_offered": d} for d in discounts]
    prepared = prepare_input_dataframe(pd.DataFrame(batch_records))
    _, delay_probs = _extract_batch_probabilities(loaded_pipeline, prepared)
    return pd.DataFrame(
        {
            "Discount_offered": list(discounts),
            "Probabilitas_Terlambat_Pct": np.round(delay_probs * 100, 2),
        }
    )


def predict_batch(
    model_name: str,
    raw_df: pd.DataFrame,
    *,
    pipeline: Any | None = None,
    threshold: float | None = None,
) -> pd.DataFrame:
    """Run vectorized batch manifest predictions and prioritize high-risk shipments."""
    if threshold is not None and not (0.0 < float(threshold) < 1.0):
        raise ValueError("threshold harus berada di antara 0 dan 1 (eksklusif).")

    if not isinstance(raw_df, pd.DataFrame) or raw_df.empty:
        raise ValueError("Data manifest tidak boleh kosong.")

    loaded_pipeline = pipeline if pipeline is not None else load_model(model_name)
    prepared_df = prepare_input_dataframe(raw_df)
    ontime_probs, delay_probs = _extract_batch_probabilities(loaded_pipeline, prepared_df)

    if threshold is None:
        pred_classes = loaded_pipeline.predict(prepared_df).astype(int)
    else:
        pred_classes = (delay_probs >= float(threshold)).astype(int)

    out = pd.DataFrame(index=raw_df.index)
    if "ID" in raw_df.columns:
        out["ID_Resi"] = raw_df["ID"].astype(str)
    else:
        out["ID_Resi"] = [f"AWB-{i + 1:04d}" for i in range(len(raw_df))]

    for col in RAW_FEATURE_COLUMNS:
        out[col] = raw_df[col].values
    out["Cost_per_gram"] = np.round(prepared_df["Cost_per_gram"].values, 4)

    out["Prediksi_Kelas"] = pred_classes
    out["Status_Prediksi"] = [TARGET_LABELS[int(c)] for c in pred_classes]
    out["Probabilitas_Terlambat_Pct"] = np.round(delay_probs * 100, 2)
    out["Probabilitas_Tepat_Waktu_Pct"] = np.round(ontime_probs * 100, 2)
    out["Tingkat_Risiko"] = [classify_risk_level(float(p)) for p in delay_probs]
    out["Tindakan_Operasional"] = [
        recommended_action(r, int(c))
        for r, c in zip(out["Tingkat_Risiko"], pred_classes)
    ]

    if TARGET_COLUMN in raw_df.columns:
        out["Aktual_Target"] = raw_df[TARGET_COLUMN].values

    return out.sort_values("Probabilitas_Terlambat_Pct", ascending=False).reset_index(drop=True)


def generate_sample_manifest(n_rows: int = 120, seed: int = 42) -> pd.DataFrame:
    """Sample a realistic daily warehouse manifest from the dataset (without target)."""
    df = load_dataset()
    sample = df.sample(n=min(n_rows, len(df)), random_state=seed).copy()
    sample["ID"] = [f"PKT-{int(v):05d}" for v in sample["ID"]]
    return sample.drop(columns=[TARGET_COLUMN]).reset_index(drop=True)


def evaluate_test_split(pipelines: Mapping[str, Any] | None = None) -> dict[str, Any]:
    """Reproduce exact 20% stratified test-set predictions and ROC/PR curves."""
    df = load_dataset()
    meta = load_project_metadata()
    X_all = prepare_input_dataframe(df)
    y_all = df[TARGET_COLUMN].astype(int)

    _, X_test, _, y_test = train_test_split(
        X_all,
        y_all,
        test_size=float(meta.get("test_size", 0.2)),
        random_state=int(meta.get("random_state", 42)),
        stratify=y_all,
    )
    y_true = y_test.to_numpy(dtype=int)

    models_eval: dict[str, dict[str, Any]] = {}
    for model_name in get_available_models():
        pipe = pipelines[model_name] if pipelines and model_name in pipelines else load_model(model_name)
        y_pred = pipe.predict(X_test).astype(int)
        _, y_prob = _extract_batch_probabilities(pipe, X_test)
        fpr, tpr, _ = roc_curve(y_true, y_prob)
        prec_curve, rec_curve, pr_thresholds = precision_recall_curve(y_true, y_prob)

        models_eval[model_name] = {
            "y_pred": y_pred,
            "y_prob": y_prob,
            "cm": confusion_matrix(y_true, y_pred),
            "roc_auc": float(roc_auc_score(y_true, y_prob)),
            "pr_auc": float(average_precision_score(y_true, y_prob)),
            "fpr": fpr,
            "tpr": tpr,
            "prec_curve": prec_curve,
            "rec_curve": rec_curve,
            "pr_thresholds": pr_thresholds,
        }

    return {"y_true": y_true, "n_test": len(y_true), "models": models_eval}


def compute_threshold_metrics(
    y_true: np.ndarray,
    y_prob: np.ndarray,
    threshold: float,
) -> dict[str, Any]:
    """Compute live classification metrics and confusion matrix at a custom threshold."""
    y_hat = (y_prob >= float(threshold)).astype(int)
    cm = confusion_matrix(y_true, y_hat)
    tn, fp, fn, tp = (int(v) for v in cm.ravel())
    return {
        "threshold": float(threshold),
        "accuracy": float(accuracy_score(y_true, y_hat)),
        "precision": float(precision_score(y_true, y_hat, zero_division=0)),
        "recall": float(recall_score(y_true, y_hat, zero_division=0)),
        "f1_score": float(f1_score(y_true, y_hat, zero_division=0)),
        "tn": tn,
        "fp": fp,
        "fn": fn,
        "tp": tp,
        "cm": cm,
    }
