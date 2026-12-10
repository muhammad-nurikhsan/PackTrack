"""View 5: Inference Pipeline Architecture, Model Contract & Team Credits."""

from __future__ import annotations

import streamlit as st

from src.inference import MODEL_DESCRIPTIONS, get_asset_path
from src.ui.data import get_metadata
from src.ui.styles import TEAM_MEMBERS, _section_header, clean_html

# ---------------------------------------------------------------------------
# View 5: Arsitektur & Info Sistem
# ---------------------------------------------------------------------------
def render_specs_view() -> None:
    meta = get_metadata()

    _section_header(
        "Dokumentasi Teknis & Arsitektur Sistem",
        "Alur Pipeline Inferensi, Kontrak Fitur & Tim Pengembang",
        "Referensi teknis integrasi model terlatih ke dalam aplikasi web serta arsip grafik hasil pelatihan.",
    )

    stages = [
        (
            "Tahap 01 • Input Data",
            "Resi Satuan & CSV Manifest",
            "Menerima 10 atribut pengiriman dari form pemeriksaan maupun unggahan file CSV manifest gudang.",
        ),
        (
            "Tahap 02 • Validasi Fitur",
            "src/preprocessing.py",
            "Memeriksa kesesuaian kategori, memastikan berat paket valid (> 0), dan menghitung rasio Cost_per_gram.",
        ),
        (
            "Tahap 03 • Transformasi",
            "Pipeline Terlatih (.joblib)",
            "Menjalankan ColumnTransformer (OneHotEncoder + StandardScaler) di dalam Pipeline scikit-learn 1.7.1.",
        ),
        (
            "Tahap 04 • Prediksi Risiko",
            "Skor Risiko & Prioritas",
            "Menghasilkan probabilitas keterlambatan, kategori On Time / At Risk / Delayed, serta simulasi jalur kirim.",
        ),
    ]
    pipes_html = "".join(
        f'<div class="pipe-card">'
        f'<div class="pipe-num">{num}</div>'
        f'<div class="pipe-title">{title}</div>'
        f'<div class="pipe-desc">{desc}</div>'
        f"</div>"
        for num, title, desc in stages
    )
    st.markdown(clean_html(f'<div class="pipes-grid">{pipes_html}</div>'), unsafe_allow_html=True)

    st.write("")
    s_left, s_right = st.columns([1.15, 1.0])
    with s_left:
        with st.container(border=True, key="card_specs_data"):
            st.markdown("##### :material/schema: Spesifikasi Dataset & Model")
            st.markdown(
                f"""
                - **Sumber Dataset:** Kaggle E-Commerce Shipping Data (`{meta['dataset_handle']}`)
                - **Definisi Target (`{meta['target_column']}`):** `1` = Paket terlambat (*Not Reached on Time*, 59,67%), `0` = Paket tiba tepat waktu (*Reached on Time*, 40,33%)
                - **Skema Validasi:** `{meta['cross_validation']}` dengan metrik optimasi `{meta['tuning_scoring']}` (split 80:20)
                - **Lingkungan Inferensi:** `scikit-learn == {meta['sklearn_version']}` • 11 kolom fitur input
                """
            )
            for m_name, m_desc in MODEL_DESCRIPTIONS.items():
                st.markdown(f"- **{m_name}:** {m_desc}")

    with s_right:
        with st.container(border=True, key="card_specs_team"):
            cards_html = "".join(
                f'<div class="team-card">'
                f'<div class="team-left">'
                f'<div class="team-avatar" style="--m-accent: {m["accent"]};">{m["initials"]}</div>'
                f'<div>'
                f'<div class="team-name">{m["name"]}</div>'
                f'<div class="team-role">{m["role"]}</div>'
                f"</div>"
                f"</div>"
                f'<span class="team-nim">{m["nim"]}</span>'
                f"</div>"
                for m in TEAM_MEMBERS
            )
            st.markdown(
                clean_html(
                    f"""
                    <div class="team-head-row">
                        <span class="team-title">Tim Pengembang</span>
                        <span class="team-class-pill">Pembelajaran Mesin RA</span>
                    </div>
                    {cards_html}
                    """
                ),
                unsafe_allow_html=True,
            )

    with st.expander(":material/photo_library: Arsip Grafik Statis Hasil Eksperimen Colab (laporan/assets/*.png)"):
        r1, r2 = st.columns(2)
        r1.image(str(get_asset_path("confusion_matrix")), caption="confusion_matrix_tuned.png", width="stretch")
        r2.image(str(get_asset_path("roc_curve")), caption="roc_curve_tuned.png", width="stretch")
        r3, r4 = st.columns(2)
        r3.image(str(get_asset_path("feature_importance")), caption="feature_importance.png", width="stretch")
        r4.image(str(get_asset_path("target_distribution")), caption="target_distribution.png", width="stretch")
        r5, r6 = st.columns(2)
        r5.image(str(get_asset_path("categorical_distributions")), caption="categorical_distributions.png", width="stretch")
        r6.image(str(get_asset_path("categorical_delay_rates")), caption="categorical_delay_rates.png", width="stretch")
        r7, r8 = st.columns(2)
        r7.image(str(get_asset_path("numeric_distributions")), caption="numeric_distributions.png", width="stretch")
        r8.image(str(get_asset_path("correlation_heatmap")), caption="correlation_heatmap.png", width="stretch")
