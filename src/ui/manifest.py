"""View 2: Bulk Warehouse Manifest Scanner & SLA Escalation Queue."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from src.inference import (
    DEFAULT_MODEL_NAME,
    generate_sample_manifest,
    get_available_models,
    predict_batch,
)
from src.ui.data import (
    _init_state,
    _sync_batch_th,
    _toggle_manifest_drawer,
    get_all_models,
    get_sample_manifest_csv,
)
from src.ui.styles import (
    COLOR_DELAY,
    COLOR_PRIMARY,
    COLOR_SAFE,
    COLOR_WARN,
    MODEL_SHORT_LABELS,
    _section_header,
    _stat_card,
    _stat_grid,
    _style_fig,
)

# ---------------------------------------------------------------------------
# View 2: Scanner Manifest (Bulk Warehouse Screening)
# ---------------------------------------------------------------------------
def render_manifest_view() -> None:
    _init_state()

    _section_header(
        "Operasional Gudang Massal",
        "Triase Risiko SLA Manifest Harian & Antrean Eskalasi",
        "Pindai ratusan resi pengiriman keluar sekaligus untuk memprioritaskan paket berisiko tinggi sebelum jadwal keberangkatan armada.",
    )

    active_drawer = st.session_state.get("manifest_drawer")
    b_th_on = bool(st.session_state.get("cfg_batch_use_th", False))
    b_th_num = float(st.session_state.get("cfg_batch_th_val", 0.45))
    cutoff_btn_label = f"Cutoff: {b_th_num:.2f}" if b_th_on else "Cutoff: Default"

    with st.container(border=True, key="card_manifest_tb"):
        tb_model, tb_up, tb_th, tb_rst = st.columns(
            [1.5, 0.85, 0.9, 0.85],
            vertical_alignment="center",
        )
        with tb_model:
            batch_model = (
                st.segmented_control(
                    "Model Pemindai",
                    options=get_available_models(),
                    default=DEFAULT_MODEL_NAME,
                    selection_mode="single",
                    format_func=lambda m: MODEL_SHORT_LABELS.get(m, m),
                    label_visibility="collapsed",
                    width="stretch",
                    key="batch_model_seg",
                )
                or DEFAULT_MODEL_NAME
            )

        with tb_up:
            st.button(
                "Unggah CSV",
                icon=":material/expand_less:" if active_drawer == "upload" else ":material/upload_file:",
                type="primary" if active_drawer == "upload" else "secondary",
                on_click=_toggle_manifest_drawer,
                args=("upload",),
                width="stretch",
                key="btn_manifest_upload_drawer",
            )

        with tb_th:
            st.button(
                cutoff_btn_label,
                icon=":material/expand_less:" if active_drawer == "cutoff" else ":material/tune:",
                type="primary" if (active_drawer == "cutoff" or b_th_on) else "secondary",
                on_click=_toggle_manifest_drawer,
                args=("cutoff",),
                width="stretch",
                key="btn_manifest_cutoff_drawer",
            )

        with tb_rst:
            if st.button(
                "Reset Sampel (120)",
                icon=":material/refresh:",
                type="secondary",
                width="stretch",
                key="btn_manifest_reset",
            ):
                st.session_state["manifest_source_df"] = generate_sample_manifest(n_rows=120, seed=42)
                st.session_state["manifest_source_name"] = "Manifest Aktif Gudang (120 Resi)"
                st.session_state["manifest_drawer"] = None

        # Inline Push-Down Strip (Never overlaps KPI cards or charts below!)
        if active_drawer == "upload":
            st.markdown('<div class="drawer-sep"></div>', unsafe_allow_html=True)
            up_left, up_right = st.columns([2.25, 0.85], vertical_alignment="center")
            with up_left:
                uploaded = st.file_uploader(
                    "Pilih file CSV manifest",
                    type=["csv"],
                    label_visibility="collapsed",
                )
                if uploaded is not None:
                    try:
                        up_df = pd.read_csv(uploaded)
                        st.session_state["manifest_source_df"] = up_df
                        st.session_state["manifest_source_name"] = f"Unggahan: {uploaded.name} ({len(up_df):,} resi)"
                    except Exception as exc:
                        st.error(f"Gagal membaca file CSV: {exc}")
            with up_right:
                st.download_button(
                    "Template CSV (25 Resi)",
                    data=get_sample_manifest_csv(),
                    file_name="packtrack_manifest_template.csv",
                    mime="text/csv",
                    icon=":material/download:",
                    width="stretch",
                )

        elif active_drawer == "cutoff":
            st.markdown('<div class="drawer-sep"></div>', unsafe_allow_html=True)
            ct_left, ct_right = st.columns([0.9, 2.2], vertical_alignment="center")
            new_b_on = ct_left.toggle(
                "Aktifkan Custom Cutoff",
                value=b_th_on,
                key="w_batch_use_th",
                on_change=_sync_batch_th,
            )
            new_b_val = ct_right.slider(
                "Ambang Probabilitas Terlambat",
                min_value=0.15,
                max_value=0.85,
                value=b_th_num,
                step=0.05,
                key="w_batch_th_val",
                disabled=not new_b_on,
                on_change=_sync_batch_th,
            )
            st.session_state["cfg_batch_use_th"] = bool(new_b_on)
            st.session_state["cfg_batch_th_val"] = float(new_b_val)

    batch_th: float | None = (
        float(st.session_state["cfg_batch_th_val"])
        if st.session_state.get("cfg_batch_use_th", False)
        else None
    )

    source_df: pd.DataFrame = st.session_state["manifest_source_df"]

    try:
        pipelines = get_all_models()
        scanned_df = predict_batch(
            batch_model,
            source_df,
            pipeline=pipelines[batch_model],
            threshold=batch_th,
        )
    except Exception as exc:
        st.error(f"Validasi manifest gagal: {exc}")
        return

    total_pkg = len(scanned_df)
    n_high = int((scanned_df["Tingkat_Risiko"] == "Tinggi").sum())
    n_med = int((scanned_df["Tingkat_Risiko"] == "Sedang").sum())
    n_low = int((scanned_df["Tingkat_Risiko"] == "Rendah").sum())

    st.markdown(
        _stat_grid(
            [
                _stat_card("Total Resi Dipindai", f"{total_pkg:,}", st.session_state["manifest_source_name"], COLOR_PRIMARY),
                _stat_card("Prioritas Eskalasi", f"{n_high:,}", f"{n_high / total_pkg * 100:.1f}% risiko tinggi (>=70%)", COLOR_DELAY),
                _stat_card("Pantauan SLA", f"{n_med:,}", f"{n_med / total_pkg * 100:.1f}% risiko sedang (40-69%)", COLOR_WARN),
                _stat_card("Pengiriman Reguler", f"{n_low:,}", f"{n_low / total_pkg * 100:.1f}% risiko rendah (<40%)", COLOR_SAFE),
            ]
        ),
        unsafe_allow_html=True,
    )

    st.write("")
    ch1, ch2 = st.columns(2, gap="medium")
    with ch1:
        with st.container(border=True, key="card_manifest_ch1"):
            wh_risk = (
                scanned_df.groupby(["Warehouse_block", "Tingkat_Risiko"], as_index=False)
                .size()
                .rename(columns={"size": "Jumlah"})
            )
            fig_wh = px.bar(
                wh_risk,
                x="Warehouse_block",
                y="Jumlah",
                color="Tingkat_Risiko",
                barmode="stack",
                color_discrete_map={"Tinggi": COLOR_DELAY, "Sedang": COLOR_WARN, "Rendah": COLOR_SAFE},
                labels={"Warehouse_block": "Blok Gudang", "Jumlah": "Jumlah Resi", "Tingkat_Risiko": "Risiko"},
            )
            _style_fig(fig_wh, height=305, title="Konsentrasi Risiko per Blok Gudang")
            st.plotly_chart(fig_wh, width="stretch")

    with ch2:
        with st.container(border=True, key="card_manifest_ch2"):
            mode_risk = (
                scanned_df.groupby(["Mode_of_Shipment", "Tingkat_Risiko"], as_index=False)
                .size()
                .rename(columns={"size": "Jumlah"})
            )
            fig_md = px.bar(
                mode_risk,
                x="Mode_of_Shipment",
                y="Jumlah",
                color="Tingkat_Risiko",
                barmode="group",
                color_discrete_map={"Tinggi": COLOR_DELAY, "Sedang": COLOR_WARN, "Rendah": COLOR_SAFE},
                labels={"Mode_of_Shipment": "Moda Transportasi", "Jumlah": "Jumlah Resi", "Tingkat_Risiko": "Risiko"},
            )
            _style_fig(fig_md, height=305, title="Sebaran Risiko per Moda Transportasi")
            st.plotly_chart(fig_md, width="stretch")

    st.write("")
    with st.container(border=True, key="card_manifest_table"):
        flt1, flt2, flt3 = st.columns([1.2, 1.1, 0.85], vertical_alignment="bottom")
        risk_filter = flt1.multiselect(
            "Filter Level Risiko",
            options=["Tinggi", "Sedang", "Rendah"],
            default=["Tinggi", "Sedang", "Rendah"],
        )
        search_id = flt2.text_input("Cari Nomor Resi", placeholder="Contoh: PKT-00")
        flt3.download_button(
            "Ekspor Hasil Triase (.csv)",
            data=scanned_df.to_csv(index=False).encode("utf-8"),
            file_name="packtrack_hasil_triase_manifest.csv",
            mime="text/csv",
            icon=":material/file_save:",
            type="primary",
            width="stretch",
        )

        view_df = scanned_df[scanned_df["Tingkat_Risiko"].isin(risk_filter)]
        if search_id.strip():
            view_df = view_df[view_df["ID_Resi"].str.contains(search_id.strip(), case=False, na=False)]

        display_cols = [
            "ID_Resi",
            "Tingkat_Risiko",
            "Probabilitas_Terlambat_Pct",
            "Status_Prediksi",
            "Tindakan_Operasional",
            "Mode_of_Shipment",
            "Warehouse_block",
            "Product_importance",
            "Discount_offered",
            "Weight_in_gms",
            "Cost_of_the_Product",
            "Cost_per_gram",
        ]
        st.dataframe(
            view_df[display_cols],
            width="stretch",
            hide_index=True,
            column_config={
                "ID_Resi": st.column_config.TextColumn("Nomor Resi"),
                "Tingkat_Risiko": st.column_config.TextColumn("Level Risiko"),
                "Probabilitas_Terlambat_Pct": st.column_config.ProgressColumn(
                    "Probabilitas Terlambat",
                    format="%.1f%%",
                    min_value=0,
                    max_value=100,
                ),
                "Status_Prediksi": st.column_config.TextColumn("Status Prediksi"),
                "Tindakan_Operasional": st.column_config.TextColumn("Tindakan Operasional"),
                "Mode_of_Shipment": st.column_config.TextColumn("Moda Kirim"),
                "Warehouse_block": st.column_config.TextColumn("Blok Gudang"),
                "Product_importance": st.column_config.TextColumn("Prioritas"),
                "Discount_offered": st.column_config.NumberColumn("Diskon", format="%d%%"),
                "Weight_in_gms": st.column_config.NumberColumn("Berat", format="%d g"),
                "Cost_of_the_Product": st.column_config.NumberColumn("Harga", format="$%d"),
                "Cost_per_gram": st.column_config.NumberColumn("Cost / Gram", format="$%.4f"),
            },
        )
