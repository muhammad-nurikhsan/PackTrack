"""Cached Streamlit data/model loaders and shared session-state callbacks."""

from __future__ import annotations

import random
from typing import Any

import pandas as pd
import streamlit as st

from src.inference import (
    DEMO_PRESETS,
    evaluate_test_split,
    generate_sample_manifest,
    get_available_models,
    load_cv_summary,
    load_dataset,
    load_feature_importance,
    load_metrics,
    load_model,
    load_project_metadata,
)
from src.preprocessing import TARGET_COLUMN

# ---------------------------------------------------------------------------
# Cached Data & Model Resources
# ---------------------------------------------------------------------------
@st.cache_data(show_spinner=False)
def get_dataset() -> pd.DataFrame:
    df = load_dataset().copy()
    df["Cost_per_gram"] = df["Cost_of_the_Product"] / df["Weight_in_gms"]
    df["Status_Label"] = df[TARGET_COLUMN].map({1: "Terlambat (1)", 0: "Tepat Waktu (0)"})
    return df


@st.cache_data(show_spinner=False)
def get_metadata() -> dict[str, Any]:
    return load_project_metadata()


@st.cache_data(show_spinner=False)
def get_metrics() -> pd.DataFrame:
    return load_metrics()


@st.cache_data(show_spinner=False)
def get_cv_summary() -> pd.DataFrame:
    return load_cv_summary()


@st.cache_data(show_spinner=False)
def get_feature_importance() -> pd.DataFrame:
    return load_feature_importance()


@st.cache_resource(show_spinner="Memuat pipeline model Machine Learning...")
def get_all_models() -> dict[str, Any]:
    return {name: load_model(name) for name in get_available_models()}


@st.cache_data(show_spinner="Menyiapkan kurva evaluasi & kalibrasi threshold...")
def get_test_evaluation() -> dict[str, Any]:
    return evaluate_test_split(get_all_models())


@st.cache_data(show_spinner=False)
def get_sample_manifest_csv() -> bytes:
    return generate_sample_manifest(n_rows=25, seed=7).to_csv(index=False).encode("utf-8")


# ---------------------------------------------------------------------------
# Session State Helpers
# ---------------------------------------------------------------------------
def _init_state() -> None:
    defaults: dict[str, Any] = {
        "selected_preset_id": "p0",
        "active_awb": "AWB-08841",
        "inp_warehouse": "F",
        "inp_mode": "Ship",
        "inp_calls": 4,
        "inp_rating": 2,
        "inp_cost": 220,
        "inp_prior": 3,
        "inp_importance": "low",
        "inp_gender": "F",
        "inp_discount": 45,
        "inp_weight": 1500,
        "disp_drawer_open": False,
        "cfg_disp_use_th": False,
        "cfg_disp_th_val": 0.45,
        "manifest_drawer": None,
        "cfg_batch_use_th": False,
        "cfg_batch_th_val": 0.45,
        "manifest_source_df": generate_sample_manifest(n_rows=120, seed=42),
        "manifest_source_name": "Manifest Aktif Gudang (120 Resi)",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def _mark_custom_input() -> None:
    st.session_state["selected_preset_id"] = "custom"
    st.session_state["active_awb"] = "AWB-KUSTOM"


def _toggle_disp_drawer() -> None:
    st.session_state["disp_drawer_open"] = not bool(st.session_state.get("disp_drawer_open", False))


def _sync_disp_th() -> None:
    if "w_disp_use_th" in st.session_state:
        st.session_state["cfg_disp_use_th"] = bool(st.session_state["w_disp_use_th"])
    if "w_disp_th_val" in st.session_state:
        st.session_state["cfg_disp_th_val"] = float(st.session_state["w_disp_th_val"])


def _toggle_manifest_drawer(panel_name: str) -> None:
    current = st.session_state.get("manifest_drawer")
    st.session_state["manifest_drawer"] = None if current == panel_name else panel_name


def _sync_batch_th() -> None:
    if "w_batch_use_th" in st.session_state:
        st.session_state["cfg_batch_use_th"] = bool(st.session_state["w_batch_use_th"])
    if "w_batch_th_val" in st.session_state:
        st.session_state["cfg_batch_th_val"] = float(st.session_state["w_batch_th_val"])


def _apply_preset(preset_key: str, awb_code: str, preset_id: str) -> None:
    p = DEMO_PRESETS[preset_key]
    st.session_state["selected_preset_id"] = preset_id
    st.session_state["active_awb"] = awb_code
    st.session_state["inp_warehouse"] = p["Warehouse_block"]
    st.session_state["inp_mode"] = p["Mode_of_Shipment"]
    st.session_state["inp_calls"] = int(p["Customer_care_calls"])
    st.session_state["inp_rating"] = int(p["Customer_rating"])
    st.session_state["inp_cost"] = int(p["Cost_of_the_Product"])
    st.session_state["inp_prior"] = int(p["Prior_purchases"])
    st.session_state["inp_importance"] = p["Product_importance"]
    st.session_state["inp_gender"] = p["Gender"]
    st.session_state["inp_discount"] = int(p["Discount_offered"])
    st.session_state["inp_weight"] = int(p["Weight_in_gms"])


def _load_random_warehouse_shipment() -> None:
    df = get_dataset()
    idx = random.randint(0, len(df) - 1)
    row = df.iloc[idx]
    st.session_state["selected_preset_id"] = "random"
    st.session_state["active_awb"] = f"AWB-{int(row['ID']):05d}"
    st.session_state["inp_warehouse"] = str(row["Warehouse_block"])
    st.session_state["inp_mode"] = str(row["Mode_of_Shipment"])
    st.session_state["inp_calls"] = int(row["Customer_care_calls"])
    st.session_state["inp_rating"] = int(row["Customer_rating"])
    st.session_state["inp_cost"] = int(row["Cost_of_the_Product"])
    st.session_state["inp_prior"] = int(row["Prior_purchases"])
    st.session_state["inp_importance"] = str(row["Product_importance"])
    st.session_state["inp_gender"] = str(row["Gender"])
    st.session_state["inp_discount"] = int(row["Discount_offered"])
    st.session_state["inp_weight"] = int(row["Weight_in_gms"])


# ---------------------------------------------------------------------------
