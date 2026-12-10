"""View 3: Interactive Historical Network Analytics & EDA Explorer."""

from __future__ import annotations

import numpy as np
import plotly.express as px
import streamlit as st

from src.preprocessing import CATEGORICAL_CHOICES, TARGET_COLUMN
from src.ui.data import get_dataset
from src.ui.styles import (
    COLOR_DELAY,
    COLOR_INDIGO,
    COLOR_PRIMARY,
    COLOR_SAFE,
    COLOR_WARN,
    _section_header,
    _stat_card,
    _stat_grid,
    _style_fig,
    get_theme_mode,
)

# ---------------------------------------------------------------------------
# View 3: Analitik Jaringan (Interactive EDA)
# ---------------------------------------------------------------------------
def render_analytics_view() -> None:
    df = get_dataset()

    _section_header(
        "Eksplorasi Data Pengiriman",
        "Analisis Pola Keterlambatan Berdasarkan Jalur, Gudang & Diskon",
        "Visualisasi interaktif 10.999 data pengiriman untuk memahami faktor penyebab keterlambatan paket e-commerce.",
    )

    with st.container(border=True, key="card_analytics_flt"):
        f1, f2, f3, f4 = st.columns([1.0, 1.0, 1.0, 1.1])
        sel_modes = f1.multiselect(
            "Moda Transportasi",
            options=list(CATEGORICAL_CHOICES["Mode_of_Shipment"]),
            default=list(CATEGORICAL_CHOICES["Mode_of_Shipment"]),
        )
        sel_blocks = f2.multiselect(
            "Blok Gudang",
            options=list(CATEGORICAL_CHOICES["Warehouse_block"]),
            default=list(CATEGORICAL_CHOICES["Warehouse_block"]),
        )
        sel_imp = f3.multiselect(
            "Prioritas Produk",
            options=list(CATEGORICAL_CHOICES["Product_importance"]),
            default=list(CATEGORICAL_CHOICES["Product_importance"]),
        )
        disc_range = f4.slider(
            "Rentang Diskon (%)",
            min_value=int(df["Discount_offered"].min()),
            max_value=int(df["Discount_offered"].max()),
            value=(int(df["Discount_offered"].min()), int(df["Discount_offered"].max())),
        )

    sub = df[
        df["Mode_of_Shipment"].isin(sel_modes)
        & df["Warehouse_block"].isin(sel_blocks)
        & df["Product_importance"].isin(sel_imp)
        & df["Discount_offered"].between(disc_range[0], disc_range[1])
    ]

    if sub.empty:
        st.warning("Tidak ada data pengiriman yang cocok dengan kombinasi filter saat ini.")
        return

    n_sub = len(sub)
    n_delay = int((sub[TARGET_COLUMN] == 1).sum())
    n_safe = int((sub[TARGET_COLUMN] == 0).sum())
    high_disc_rate = (
        (sub.loc[sub["Discount_offered"] > 10, TARGET_COLUMN] == 1).mean() * 100
        if (sub["Discount_offered"] > 10).any()
        else 0.0
    )

    st.markdown(
        _stat_grid(
            [
                _stat_card("Volume Terfilter", f"{n_sub:,}", f"{n_sub / len(df) * 100:.1f}% dari total data", COLOR_PRIMARY),
                _stat_card("Paket Terlambat", f"{n_delay:,}", f"{n_delay / n_sub * 100:.2f}% melanggar SLA", COLOR_DELAY),
                _stat_card("Tiba Tepat Waktu", f"{n_safe:,}", f"{n_safe / n_sub * 100:.2f}% sesuai jadwal", COLOR_SAFE),
                _stat_card("Delay Diskon >10%", f"{high_disc_rate:.1f}%", f"Rata-rata berat: {sub['Weight_in_gms'].mean():,.0f} g", COLOR_WARN),
            ]
        ),
        unsafe_allow_html=True,
    )

    st.write("")
    with st.container(border=True, key="card_analytics_tabs"):
        t1, t2, t3, t4 = st.tabs(
            [
                ":material/hub: Hierarki Jaringan & Koridor",
                ":material/percent: Efek Ambang Diskon & Berat",
                ":material/payments: Densitas Nilai & Kontak CS",
                ":material/grid_on: Matriks Korelasi Fitur",
            ]
        )

        with t1:
            g1, g2 = st.columns([1.05, 1.25])
            with g1:
                sun_df = (
                    sub.groupby(["Mode_of_Shipment", "Warehouse_block", "Product_importance"], as_index=False)
                    .agg(Volume=(TARGET_COLUMN, "count"), Delay_Rate=(TARGET_COLUMN, "mean"))
                )
                sun_df["Delay_Pct"] = np.round(sun_df["Delay_Rate"] * 100, 2)
                fig_sun = px.sunburst(
                    sun_df,
                    path=["Mode_of_Shipment", "Warehouse_block", "Product_importance"],
                    values="Volume",
                    color="Delay_Pct",
                    color_continuous_scale=[COLOR_SAFE, COLOR_WARN, COLOR_DELAY],
                    labels={"Delay_Pct": "% Terlambat"},
                )
                _style_fig(fig_sun, height=370, title="Drill-Down: Moda Kirim > Blok Gudang > Prioritas")
                st.plotly_chart(fig_sun, width="stretch")

            with g2:
                corridor = (
                    sub.groupby(["Warehouse_block", "Mode_of_Shipment"], as_index=False)
                    .agg(Total=(TARGET_COLUMN, "count"), Delay_Rate=(TARGET_COLUMN, "mean"))
                )
                corridor["Delay_Pct"] = np.round(corridor["Delay_Rate"] * 100, 2)
                fig_cor = px.bar(
                    corridor,
                    x="Warehouse_block",
                    y="Delay_Pct",
                    color="Mode_of_Shipment",
                    barmode="group",
                    text="Delay_Pct",
                    color_discrete_sequence=[COLOR_PRIMARY, COLOR_INDIGO, COLOR_WARN],
                    labels={"Warehouse_block": "Blok Gudang", "Delay_Pct": "Rasio Terlambat (%)"},
                )
                fig_cor.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
                fig_cor.update_yaxes(range=[0, max(100, float(corridor["Delay_Pct"].max()) + 12)])
                _style_fig(fig_cor, height=370, title="Persentase Keterlambatan per Blok Gudang x Moda")
                st.plotly_chart(fig_cor, width="stretch")

        with t2:
            d1, d2 = st.columns(2)
            with d1:
                fig_disc = px.histogram(
                    sub,
                    x="Discount_offered",
                    color="Status_Label",
                    nbins=32,
                    barmode="overlay",
                    opacity=0.80,
                    color_discrete_map={"Terlambat (1)": COLOR_DELAY, "Tepat Waktu (0)": COLOR_SAFE},
                    labels={"Discount_offered": "Diskon Promo (%)"},
                )
                vline_clr = "#DC6B27" if get_theme_mode() == "light" else "#E58542"
                fig_disc.add_vline(
                    x=10.5,
                    line_dash="dash",
                    line_color=vline_clr,
                    annotation_text="Ambang Kritis (>10%)",
                )
                _style_fig(fig_disc, height=360, title="Lonjakan Keterlambatan pada Diskon > 10%")
                st.plotly_chart(fig_disc, width="stretch")

            with d2:
                fig_w = px.histogram(
                    sub,
                    x="Weight_in_gms",
                    color="Status_Label",
                    nbins=32,
                    barmode="overlay",
                    opacity=0.80,
                    color_discrete_map={"Terlambat (1)": COLOR_DELAY, "Tepat Waktu (0)": COLOR_SAFE},
                    labels={"Weight_in_gms": "Berat Paket (gram)"},
                )
                _style_fig(fig_w, height=360, title="Distribusi Berat Paket terhadap Status Pengiriman")
                st.plotly_chart(fig_w, width="stretch")

        with t3:
            p1, p2 = st.columns(2)
            with p1:
                fig_cpg = px.box(
                    sub,
                    x="Status_Label",
                    y="Cost_per_gram",
                    color="Status_Label",
                    color_discrete_map={"Terlambat (1)": COLOR_DELAY, "Tepat Waktu (0)": COLOR_SAFE},
                    labels={"Cost_per_gram": "Cost_per_gram ($/g)", "Status_Label": "Status"},
                )
                _style_fig(fig_cpg, height=350, title="Sebaran Fitur Rekayasa Cost_per_gram ($/g)")
                st.plotly_chart(fig_cpg, width="stretch")

            with p2:
                calls_df = (
                    sub.groupby("Customer_care_calls", as_index=False)
                    .agg(Volume=(TARGET_COLUMN, "count"), Delay_Rate=(TARGET_COLUMN, "mean"))
                )
                calls_df["Delay_Pct"] = np.round(calls_df["Delay_Rate"] * 100, 2)
                fig_calls = px.line(
                    calls_df,
                    x="Customer_care_calls",
                    y="Delay_Pct",
                    markers=True,
                    labels={"Customer_care_calls": "Frekuensi Panggilan CS", "Delay_Pct": "Rasio Terlambat (%)"},
                )
                fig_calls.update_traces(line_color=COLOR_PRIMARY, line_width=3, marker_size=8)
                _style_fig(fig_calls, height=350, title="Tren Keterlambatan vs Frekuensi Kontak CS")
                st.plotly_chart(fig_calls, width="stretch")

        with t4:
            corr_cols = [
                "Discount_offered",
                "Weight_in_gms",
                "Cost_per_gram",
                "Cost_of_the_Product",
                "Customer_care_calls",
                "Prior_purchases",
                "Customer_rating",
                TARGET_COLUMN,
            ]
            corr_mat = sub[corr_cols].corr().round(3)
            corr_mid = "#FFFFFF" if get_theme_mode() == "light" else "#1D2229"
            fig_corr = px.imshow(
                corr_mat,
                text_auto=".2f",
                color_continuous_scale=[[0.0, COLOR_INDIGO], [0.5, corr_mid], [1.0, COLOR_PRIMARY]],
                zmin=-0.8,
                zmax=0.8,
                aspect="auto",
            )
            _style_fig(fig_corr, height=420, title="Matriks Korelasi Pearson Fitur Numerik & Target")
            st.plotly_chart(fig_corr, width="stretch")

    with st.expander(":material/table_view: Sampel Data Mentah & Statistik Deskriptif"):
        dt1, dt2 = st.tabs(["50 Baris Sampel", "Statistik Deskriptif"])
        with dt1:
            st.dataframe(sub.drop(columns=["Status_Label"]).head(50), width="stretch", hide_index=True)
        with dt2:
            num_cols = [
                "Customer_care_calls",
                "Customer_rating",
                "Cost_of_the_Product",
                "Prior_purchases",
                "Discount_offered",
                "Weight_in_gms",
                "Cost_per_gram",
            ]
            st.dataframe(sub[num_cols].describe().T.round(3), width="stretch")
