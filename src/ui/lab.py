"""View 4: Supervised Model Benchmark & Live Precision-Recall Threshold Lab."""

from __future__ import annotations

import json

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from src.inference import (
    DEFAULT_MODEL_NAME,
    compute_threshold_metrics,
    get_available_models,
)
from src.ui.data import (
    get_cv_summary,
    get_feature_importance,
    get_metrics,
    get_test_evaluation,
)
from src.ui.styles import (
    COLOR_DELAY,
    COLOR_PRIMARY,
    COLOR_SAFE,
    COLOR_SLATE,
    COLOR_WARN,
    MODEL_COLORS,
    _section_header,
    _stat_card,
    _stat_grid,
    _style_fig,
    get_theme_mode,
)

# ---------------------------------------------------------------------------
# View 4: Evaluasi & Threshold Lab
# ---------------------------------------------------------------------------
def render_lab_view() -> None:
    metrics_df = get_metrics().copy()
    cv_df = get_cv_summary()
    fi_df = get_feature_importance()
    eval_data = get_test_evaluation()

    metrics_df["pr_auc"] = metrics_df["model"].map(
        {m: eval_data["models"][m]["pr_auc"] for m in get_available_models()}
    )

    _section_header(
        "Komparasi Model & Kalibrasi Ambang Keputusan",
        "Benchmark 3 Model Klasifikasi & Precision-Recall Threshold Lab",
        f"Dievaluasi pada {eval_data['n_test']:,} data uji (20% stratified test split) hasil optimasi 5-Fold Stratified Cross-Validation.",
    )

    best_f1 = metrics_df.sort_values("f1_score", ascending=False).iloc[0]
    rf_row = metrics_df.loc[metrics_df["model"] == DEFAULT_MODEL_NAME].iloc[0]
    best_rec = metrics_df.sort_values("recall", ascending=False).iloc[0]

    st.markdown(
        _stat_grid(
            [
                _stat_card(
                    "Skor Tertinggi F1 & AUC",
                    str(best_f1["model"]),
                    f"F1 {best_f1['f1_score']:.4f} • ROC {best_f1['roc_auc']:.4f} • PR-AUC {best_f1['pr_auc']:.4f}",
                    COLOR_SAFE,
                ),
                _stat_card(
                    "Model Utama (Ensemble)",
                    str(rf_row["model"]),
                    f"F1 {rf_row['f1_score']:.4f} • Recall {rf_row['recall']:.4f} • Feature Importance",
                    COLOR_PRIMARY,
                ),
                _stat_card(
                    "Recall Bawaan Tertinggi",
                    str(best_rec["model"]),
                    f"Recall {best_rec['recall']:.4f} • F1 {best_rec['f1_score']:.4f}",
                    COLOR_WARN,
                ),
            ]
        ),
        unsafe_allow_html=True,
    )

    st.write("")
    with st.container(border=True, key="card_lab_bench"):
        st.markdown("##### :material/leaderboard: Matriks Perbandingan Performa (2.200 Data Uji)")
        disp = metrics_df.rename(
            columns={
                "model": "Model",
                "accuracy": "Accuracy",
                "precision": "Precision",
                "recall": "Recall",
                "f1_score": "F1-score",
                "roc_auc": "ROC-AUC",
                "pr_auc": "PR-AUC",
            }
        )
        metric_cols = ["Accuracy", "Precision", "Recall", "F1-score", "ROC-AUC", "PR-AUC"]
        st.dataframe(
            disp.style.format({c: "{:.4f}" for c in metric_cols}).highlight_max(
                subset=metric_cols, color="rgba(85, 169, 130, 0.25)"
            ),
            width="stretch",
            hide_index=True,
        )

    st.write("")
    with st.container(border=True, key="card_lab_conclusion"):
        st.markdown("##### :material/fact_check: Analisis Perbandingan & Alasan Pemilihan Model Utama")
        st.markdown(
            "- **SVM Tuned (`F1: 0.6888`, `ROC-AUC: 0.7491`, `Precision: 0.7934`):** Unggul tipis pada pemisahan linear dan ketepatan prediksi positif, namun memiliki *Recall* kelas terlambat paling rendah (`0.6085`) sehingga lebih banyak paket berisiko yang terlewat pada batas bawaan.\n"
            "- **Decision Tree Tuned (`Recall: 0.6664`, `F1: 0.6874`):** Paling sensitif menangkap paket terlambat, tetapi menghasilkan peringatan palsu (*False Positive*) tertinggi (`Precision: 0.7097`, `ROC-AUC: 0.7018`).\n"
            "- **Random Forest Tuned (`Model Operasional Utama`, `F1: 0.6845`, `Recall: 0.6139`, `ROC-AUC: 0.7323`):** Dipilih sebagai model bawaan aplikasi karena lebih seimbang menangkap paket terlambat dibanding SVM (selisih F1 hanya `0.0043`), jauh lebih stabil terhadap variasi fitur non-linear dibanding pohon tunggal, serta mampu menampilkan **Feature Importance** untuk membantu tim gudang memahami faktor penyebab risiko."
        )

    st.write("")
    with st.container(border=True, key="card_lab_tabs"):
        tab_th, tab_curves, tab_cm, tab_fi = st.tabs(
            [
                ":material/tune: Simulator Threshold Interaktif",
                ":material/ssid_chart: Kurva ROC & Precision-Recall",
                ":material/apps: Confusion Matrix",
                ":material/bar_chart_4_bars: Feature Importance Random Forest",
            ]
        )

        with tab_th:
            th_c1, th_c2 = st.columns([1.0, 1.45])
            with th_c1:
                sim_model = st.selectbox("Model yang Dikalibrasi", options=get_available_models(), key="lab_model")
                sim_th = st.slider(
                    "Ambang Probabilitas Terlambat (Threshold)",
                    min_value=0.15,
                    max_value=0.85,
                    value=0.45,
                    step=0.01,
                    key="lab_th",
                )
                y_true = eval_data["y_true"]
                y_prob = eval_data["models"][sim_model]["y_prob"]
                base_m = compute_threshold_metrics(y_true, y_prob, 0.50)
                cur_m = compute_threshold_metrics(y_true, y_prob, sim_th)

                ma, mb = st.columns(2)
                ma.metric("F1-Score", f"{cur_m['f1_score']:.4f}", f"{cur_m['f1_score'] - base_m['f1_score']:+.4f} vs 0.50")
                mb.metric("Recall (Terlambat)", f"{cur_m['recall']:.4f}", f"{cur_m['recall'] - base_m['recall']:+.4f} vs 0.50")
                mc, md = st.columns(2)
                mc.metric("Precision (Terlambat)", f"{cur_m['precision']:.4f}", f"{cur_m['precision'] - base_m['precision']:+.4f} vs 0.50")
                md.metric(
                    "Terlambat Terlewat (FN)",
                    f"{cur_m['fn']} resi",
                    f"{cur_m['fn'] - base_m['fn']:+d} vs 0.50",
                    delta_color="inverse",
                )

            with th_c2:
                grid_ths = np.linspace(0.10, 0.90, 81)
                curve_df = pd.DataFrame([compute_threshold_metrics(y_true, y_prob, float(t)) for t in grid_ths])

                fig_th = go.Figure()
                for col_key, label_txt, clr in [
                    ("precision", "Precision", COLOR_PRIMARY),
                    ("recall", "Recall", COLOR_WARN),
                    ("f1_score", "F1-Score", COLOR_SAFE),
                ]:
                    fig_th.add_trace(
                        go.Scatter(
                            x=curve_df["threshold"],
                            y=curve_df[col_key],
                            mode="lines",
                            name=label_txt,
                            line={"width": 2.6, "color": clr},
                        )
                    )
                fig_th.add_vline(
                    x=sim_th,
                    line_dash="dash",
                    line_color=COLOR_DELAY,
                    annotation_text=f"Threshold = {sim_th:.2f}",
                )
                fig_th.update_xaxes(title="Decision Threshold")
                fig_th.update_yaxes(title="Skor Metrik", range=[0.0, 1.05])
                _style_fig(fig_th, height=345, title=f"Tradeoff Precision-Recall-F1 ({sim_model})")
                st.plotly_chart(fig_th, width="stretch")

        with tab_curves:
            rc1, rc2 = st.columns(2)
            with rc1:
                fig_roc = go.Figure()
                for m_name, m_ev in eval_data["models"].items():
                    fig_roc.add_trace(
                        go.Scatter(
                            x=m_ev["fpr"],
                            y=m_ev["tpr"],
                            mode="lines",
                            name=f"{m_name} ({m_ev['roc_auc']:.4f})",
                            line={"width": 2.5, "color": MODEL_COLORS[m_name]},
                        )
                    )
                fig_roc.add_trace(
                    go.Scatter(
                        x=[0, 1],
                        y=[0, 1],
                        mode="lines",
                        name="Acak (0.5000)",
                        line={"dash": "dash", "color": COLOR_SLATE, "width": 1.4},
                    )
                )
                fig_roc.update_xaxes(title="False Positive Rate")
                fig_roc.update_yaxes(title="True Positive Rate (Recall)")
                _style_fig(fig_roc, height=375, title="Perbandingan Kurva ROC")
                st.plotly_chart(fig_roc, width="stretch")

            with rc2:
                fig_pr = go.Figure()
                baseline_pos = float(np.mean(eval_data["y_true"] == 1))
                for m_name, m_ev in eval_data["models"].items():
                    fig_pr.add_trace(
                        go.Scatter(
                            x=m_ev["rec_curve"],
                            y=m_ev["prec_curve"],
                            mode="lines",
                            name=f"{m_name} ({m_ev['pr_auc']:.4f})",
                            line={"width": 2.5, "color": MODEL_COLORS[m_name]},
                        )
                    )
                fig_pr.add_hline(
                    y=baseline_pos,
                    line_dash="dash",
                    line_color=COLOR_SLATE,
                    annotation_text=f"Rasio Kelas Positif ({baseline_pos:.2f})",
                )
                fig_pr.update_xaxes(title="Recall")
                fig_pr.update_yaxes(title="Precision")
                _style_fig(fig_pr, height=375, title="Perbandingan Precision-Recall Curve (PR-AUC)")
                st.plotly_chart(fig_pr, width="stretch")

        with tab_cm:
            cm_scale = (
                [[0.0, "#F2F4F7"], [0.5, "#6894C7"], [1.0, "#DC6B27"]]
                if get_theme_mode() == "light"
                else [[0.0, "#171B21"], [0.5, "#6894C7"], [1.0, "#E58542"]]
            )
            cm_cols = st.columns(3)
            for idx, m_name in enumerate(get_available_models()):
                cm = eval_data["models"][m_name]["cm"]
                cm_pct = cm / cm.sum() * 100
                annot = np.array(
                    [
                        [f"TN: {cm[0,0]}\n({cm_pct[0,0]:.1f}%)", f"FP: {cm[0,1]}\n({cm_pct[0,1]:.1f}%)"],
                        [f"FN: {cm[1,0]}\n({cm_pct[1,0]:.1f}%)", f"TP: {cm[1,1]}\n({cm_pct[1,1]:.1f}%)"],
                    ]
                )
                fig_cm = go.Figure(
                    data=go.Heatmap(
                        z=cm,
                        x=["Pred: Tepat Waktu (0)", "Pred: Terlambat (1)"],
                        y=["Aktual: Tepat Waktu (0)", "Aktual: Terlambat (1)"],
                        text=annot,
                        texttemplate="%{text}",
                        colorscale=cm_scale,
                        showscale=False,
                    )
                )
                fig_cm.update_yaxes(autorange="reversed")
                _style_fig(fig_cm, height=310, title=m_name)
                cm_cols[idx].plotly_chart(fig_cm, width="stretch")

        with tab_fi:
            top_n = fi_df.head(12).copy()
            top_n["Clean_Feature"] = (
                top_n["feature"]
                .str.replace("numeric__", "", regex=False)
                .str.replace("categorical__", "", regex=False)
            )
            top_n["Pct"] = np.round(top_n["importance"] * 100, 2)
            top_n_plot = top_n.iloc[::-1]

            fi_c1, fi_c2 = st.columns([1.45, 1.0])
            with fi_c1:
                fi_scale = (
                    ["#DCE2EC", "#E5A443", "#DC6B27"]
                    if get_theme_mode() == "light"
                    else ["#242B33", "#E5A443", "#E58542"]
                )
                fig_fi = px.bar(
                    top_n_plot,
                    x="Pct",
                    y="Clean_Feature",
                    orientation="h",
                    text="Pct",
                    color="Pct",
                    color_continuous_scale=fi_scale,
                    labels={"Pct": "Kontribusi (%)", "Clean_Feature": "Fitur"},
                )
                fig_fi.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
                fig_fi.update_xaxes(range=[0, float(top_n["Pct"].max()) + 6])
                fig_fi.update_layout(coloraxis_showscale=False)
                _style_fig(fig_fi, height=390, title="Top 12 Feature Importance (Random Forest Tuned)")
                st.plotly_chart(fig_fi, width="stretch")

            with fi_c2:
                st.dataframe(
                    top_n[["Clean_Feature", "Pct"]].rename(
                        columns={"Clean_Feature": "Fitur", "Pct": "Kontribusi (%)"}
                    ),
                    width="stretch",
                    hide_index=True,
                )

    st.write("")
    with st.container(border=True, key="card_lab_cv"):
        st.markdown("##### :material/discover_tune: Hasil Hyperparameter Tuning (5-Fold Stratified CV)")
        cv_disp = cv_df.copy()

        def _fmt_params(raw_json: str) -> str:
            try:
                parsed = json.loads(raw_json)
                return ", ".join(f"{k.replace('model__', '')}={v}" for k, v in parsed.items())
            except Exception:
                return str(raw_json)

        cv_disp["best_params"] = cv_disp["best_params"].apply(_fmt_params)
        cv_disp = cv_disp.rename(
            columns={
                "model": "Model",
                "best_cv_f1": "Best CV F1",
                "training_seconds": "Durasi Tuning (detik)",
                "best_params": "Kombinasi Hyperparameter Terbaik",
            }
        )
        st.dataframe(
            cv_disp.style.format({"Best CV F1": "{:.4f}", "Durasi Tuning (detik)": "{:.2f}"}),
            width="stretch",
            hide_index=True,
        )
