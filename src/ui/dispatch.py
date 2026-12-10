"""View 1: Live Shipment SLA Risk Inspector & What-If Route Simulator."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from src.inference import (
    DEFAULT_MODEL_NAME,
    DEMO_PRESETS,
    FEATURE_INPUT_RANGES,
    diagnose_risk_factors,
    get_available_models,
    predict_all_models,
    recommended_action,
    simulate_discount_sensitivity,
    simulate_route_alternatives,
)
from src.preprocessing import (
    CATEGORICAL_CHOICES,
    compute_cost_per_gram,
    prepare_input_dataframe,
)
from src.ui.data import (
    _apply_preset,
    _init_state,
    _load_random_warehouse_shipment,
    _mark_custom_input,
    _sync_disp_th,
    _toggle_disp_drawer,
    get_all_models,
)
from src.ui.styles import (
    COLOR_DELAY,
    COLOR_PRIMARY,
    COLOR_SAFE,
    COLOR_WARN,
    GENDER_DISPLAY,
    IMPORTANCE_DISPLAY,
    MODE_DISPLAY,
    MODEL_SHORT_LABELS,
    SVG_ALERT,
    SVG_ARROW,
    SVG_CHECK,
    _section_header,
    _style_fig,
    clean_html,
    get_active_palette,
)

# ---------------------------------------------------------------------------
# View 1 (Default Landing): Cek & Simulasi Resi (Product-First Workbench)
# ---------------------------------------------------------------------------
def render_dispatch_view() -> None:
    _init_state()

    _section_header(
        "Prediksi Risiko Paket Satuan",
        "Cek Potensi Keterlambatan Paket & Simulasi Jalur Kirim",
        "Pilih sampel resi atau sesuaikan spesifikasi paket untuk melihat probabilitas keterlambatan dan perbandingan tiga model secara langsung.",
    )

    preset_keys = list(DEMO_PRESETS.keys())
    active_pid = st.session_state.get("selected_preset_id", "p0")
    rand_label = (
        f"{st.session_state['active_awb']} • Sampel Acak"
        if active_pid == "random"
        else "Ambil Resi Acak Gudang"
    )

    q1, q2, q3, q4 = st.columns(4, gap="small")
    q1.button(
        "AWB-08841 • Promo Risiko Tinggi",
        icon=":material/warning:",
        type="primary" if active_pid == "p0" else "secondary",
        on_click=_apply_preset,
        args=(preset_keys[0], "AWB-08841", "p0"),
        width="stretch",
    )
    q2.button(
        "AWB-03092 • Kargo Berat Aman",
        icon=":material/verified:",
        type="primary" if active_pid == "p1" else "secondary",
        on_click=_apply_preset,
        args=(preset_keys[1], "AWB-03092", "p1"),
        width="stretch",
    )
    q3.button(
        "AWB-05120 • Kasus Beda Model",
        icon=":material/compare_arrows:",
        type="primary" if active_pid == "p2" else "secondary",
        on_click=_apply_preset,
        args=(preset_keys[2], "AWB-05120", "p2"),
        width="stretch",
    )
    q4.button(
        rand_label,
        icon=":material/shuffle:",
        type="primary" if active_pid == "random" else "secondary",
        on_click=_load_random_warehouse_shipment,
        width="stretch",
    )

    ctrl_col, live_col = st.columns([1.0, 1.32], gap="medium")

    with ctrl_col:
        with st.container(border=True, key="card_dispatch_ctrl"):
            st.markdown("##### :material/package_2: Spesifikasi Paket & Jalur Pengiriman")
            c_a, c_b = st.columns(2)
            mode_of_shipment = c_a.selectbox(
                "Moda Transportasi",
                options=list(CATEGORICAL_CHOICES["Mode_of_Shipment"]),
                format_func=lambda x: MODE_DISPLAY.get(x, x),
                key="inp_mode",
                on_change=_mark_custom_input,
            )
            warehouse_block = c_b.selectbox(
                "Blok Gudang Asal",
                options=list(CATEGORICAL_CHOICES["Warehouse_block"]),
                format_func=lambda x: f"Hub Blok {x}",
                key="inp_warehouse",
                on_change=_mark_custom_input,
            )

            c_c, c_d = st.columns(2)
            product_importance = c_c.selectbox(
                "Prioritas Barang",
                options=list(CATEGORICAL_CHOICES["Product_importance"]),
                format_func=lambda x: IMPORTANCE_DISPLAY.get(x, x),
                key="inp_importance",
                on_change=_mark_custom_input,
            )
            gender = c_d.selectbox(
                "Gender Pelanggan",
                options=list(CATEGORICAL_CHOICES["Gender"]),
                format_func=lambda x: GENDER_DISPLAY.get(x, x),
                key="inp_gender",
                on_change=_mark_custom_input,
            )

            c_e, c_f = st.columns(2)
            weight_in_gms = c_e.number_input(
                "Berat Paket (gram)",
                min_value=1,
                max_value=FEATURE_INPUT_RANGES["Weight_in_gms"]["max"],
                step=50,
                key="inp_weight",
                on_change=_mark_custom_input,
            )
            cost_of_product = c_f.number_input(
                "Nilai Produk (USD)",
                min_value=1,
                max_value=FEATURE_INPUT_RANGES["Cost_of_the_Product"]["max"],
                step=5,
                key="inp_cost",
                on_change=_mark_custom_input,
            )

            discount_offered = st.slider(
                "Diskon Promo (%)",
                min_value=FEATURE_INPUT_RANGES["Discount_offered"]["min"],
                max_value=FEATURE_INPUT_RANGES["Discount_offered"]["max"],
                key="inp_discount",
                on_change=_mark_custom_input,
            )

            c_g, c_h, c_i = st.columns(3)
            customer_care_calls = c_g.number_input(
                "Kontak CS",
                min_value=FEATURE_INPUT_RANGES["Customer_care_calls"]["min"],
                max_value=FEATURE_INPUT_RANGES["Customer_care_calls"]["max"],
                key="inp_calls",
                on_change=_mark_custom_input,
            )
            customer_rating = c_h.selectbox(
                "Rating (1-5)",
                options=[1, 2, 3, 4, 5],
                key="inp_rating",
                on_change=_mark_custom_input,
            )
            prior_purchases = c_i.number_input(
                "Repeat Order",
                min_value=FEATURE_INPUT_RANGES["Prior_purchases"]["min"],
                max_value=FEATURE_INPUT_RANGES["Prior_purchases"]["max"],
                key="inp_prior",
                on_change=_mark_custom_input,
            )

            st.divider()
            st.markdown("##### :material/memory: Pengaturan Model Prediksi")
            selected_model = (
                st.segmented_control(
                    "Model Prediksi Utama",
                    options=get_available_models(),
                    default=DEFAULT_MODEL_NAME,
                    selection_mode="single",
                    format_func=lambda m: MODEL_SHORT_LABELS.get(m, m),
                    label_visibility="collapsed",
                    width="stretch",
                    key="disp_model_seg",
                )
                or DEFAULT_MODEL_NAME
            )
            disp_drawer_open = bool(st.session_state.get("disp_drawer_open", False))
            disp_th_active = bool(st.session_state.get("cfg_disp_use_th", False))
            disp_cur_val = float(st.session_state.get("cfg_disp_th_val", 0.45))
            disp_btn_label = (
                f"Threshold Aktif: {disp_cur_val:.2f}"
                if disp_th_active
                else "Kalibrasi Threshold (Default)"
            )
            st.button(
                disp_btn_label,
                icon=":material/expand_less:" if disp_drawer_open else ":material/tune:",
                type="primary" if (disp_drawer_open or disp_th_active) else "secondary",
                on_click=_toggle_disp_drawer,
                width="stretch",
                key="btn_toggle_disp_th",
            )
            if disp_drawer_open:
                st.markdown('<div class="drawer-sep"></div>', unsafe_allow_html=True)
                d_t1, d_t2 = st.columns([0.95, 1.35], vertical_alignment="center")
                new_disp_use = d_t1.toggle(
                    "Custom Cutoff",
                    value=disp_th_active,
                    key="w_disp_use_th",
                    on_change=_sync_disp_th,
                )
                new_disp_val = d_t2.slider(
                    "Batas Probabilitas Terlambat",
                    min_value=0.10,
                    max_value=0.90,
                    value=disp_cur_val,
                    step=0.05,
                    key="w_disp_th_val",
                    disabled=not new_disp_use,
                    on_change=_sync_disp_th,
                )
                st.session_state["cfg_disp_use_th"] = bool(new_disp_use)
                st.session_state["cfg_disp_th_val"] = float(new_disp_val)

            th_val: float | None = (
                float(st.session_state["cfg_disp_th_val"])
                if st.session_state.get("cfg_disp_use_th", False)
                else None
            )

    raw_input = {
        "Warehouse_block": warehouse_block,
        "Mode_of_Shipment": mode_of_shipment,
        "Customer_care_calls": int(customer_care_calls),
        "Customer_rating": int(customer_rating),
        "Cost_of_the_Product": int(cost_of_product),
        "Prior_purchases": int(prior_purchases),
        "Product_importance": product_importance,
        "Gender": gender,
        "Discount_offered": int(discount_offered),
        "Weight_in_gms": int(weight_in_gms),
    }

    pipelines = get_all_models()
    all_results = predict_all_models(raw_input, pipelines=pipelines, threshold=th_val)
    result_map = {r.model_name: r for r in all_results}
    primary = result_map[selected_model]
    prepared_df = prepare_input_dataframe(raw_input)
    diagnostics = diagnose_risk_factors(raw_input)
    action_txt = recommended_action(primary.risk_level, primary.predicted_class)
    live_cpg = compute_cost_per_gram(cost_of_product, weight_in_gms)

    with live_col:
        if primary.risk_level == "Tinggi":
            badge_cls = "badge-delay"
            badge_svg = SVG_ALERT
            badge_txt = "Delayed • Risiko Tinggi"
        elif primary.risk_level == "Sedang":
            badge_cls = "badge-warn"
            badge_svg = SVG_ALERT
            badge_txt = "At Risk • Risiko Sedang"
        else:
            badge_cls = "badge-safe"
            badge_svg = SVG_CHECK
            badge_txt = "On Time • Risiko Rendah"

        pred_class_txt = "Terlambat (1)" if primary.predicted_class == 1 else "Tepat Waktu (0)"
        policy_txt = (
            f"Threshold {primary.threshold_used:.2f}"
            if primary.threshold_used is not None
            else "Batas Bawaan Model"
        )

        st.markdown(
            clean_html(
                f"""
                <div class="waybill">
                    <div class="waybill-head">
                        <span class="waybill-id">{st.session_state['active_awb']} &bull; {primary.model_name.upper()}</span>
                        <span class="{badge_cls}">{badge_svg} {badge_txt}</span>
                    </div>
                    <div class="waybill-corridor">
                        <div>
                            <div class="corridor-k">Gudang Asal</div>
                            <div class="corridor-v">Gudang Blok {warehouse_block}</div>
                        </div>
                        <div>{SVG_ARROW}</div>
                        <div>
                            <div class="corridor-k">Jalur Pengiriman</div>
                            <div class="corridor-v">{MODE_DISPLAY[mode_of_shipment]}</div>
                        </div>
                        <div style="text-align:right;">
                            <div class="corridor-k">Prediksi Kelas</div>
                            <div class="corridor-v">{pred_class_txt}</div>
                        </div>
                    </div>
                    <div class="waybill-specs">
                        <div class="spec-box">
                            <div class="spec-k">Berat</div>
                            <div class="spec-v">{weight_in_gms:,} g</div>
                        </div>
                        <div class="spec-box">
                            <div class="spec-k">Harga</div>
                            <div class="spec-v">${cost_of_product}</div>
                        </div>
                        <div class="spec-box">
                            <div class="spec-k">Diskon</div>
                            <div class="spec-v">{discount_offered}%</div>
                        </div>
                        <div class="spec-box">
                            <div class="spec-k">Cost / Gram</div>
                            <div class="spec-v">${live_cpg:.4f}</div>
                        </div>
                    </div>
                    <div class="sla-banner">
                        <span><strong>Rekomendasi Operasional:</strong> {action_txt}</span>
                        <span style="font-family:'JetBrains Mono',monospace; font-size:0.75rem; color:var(--text-muted);">{policy_txt}</span>
                    </div>
                </div>
                """
            ),
            unsafe_allow_html=True,
        )

        g_col, c_col = st.columns([1.0, 1.05], gap="small")
        with g_col:
            with st.container(border=True, key="card_disp_gauge"):
                pal = get_active_palette()
                prob_pct = round(primary.delay_probability * 100, 1)
                bar_clr = (
                    COLOR_DELAY
                    if primary.risk_level == "Tinggi"
                    else (COLOR_WARN if primary.risk_level == "Sedang" else COLOR_SAFE)
                )
                fig_gauge = go.Figure(
                    go.Indicator(
                        mode="gauge+number",
                        value=prob_pct,
                        number={"suffix": "%", "font": {"size": 34, "color": pal["plot_title"], "family": "JetBrains Mono"}},
                        title={"text": "Probabilitas Terlambat", "font": {"size": 13, "color": pal["text_muted"]}},
                        gauge={
                            "axis": {"range": [0, 100], "tickwidth": 1},
                            "bar": {"color": bar_clr, "thickness": 0.32},
                            "bgcolor": pal["gauge_bg"],
                            "borderwidth": 1,
                            "bordercolor": pal["gauge_border"],
                            "steps": [
                                {"range": [0, 40], "color": "rgba(85, 169, 130, 0.16)"},
                                {"range": [40, 70], "color": "rgba(230, 173, 85, 0.16)"},
                                {"range": [70, 100], "color": "rgba(225, 111, 100, 0.18)"},
                            ],
                            "threshold": {
                                "line": {"color": pal["gauge_threshold"], "width": 2},
                                "thickness": 0.8,
                                "value": (primary.threshold_used * 100) if primary.threshold_used else 50.0,
                            },
                        },
                    )
                )
                _style_fig(fig_gauge, height=265)
                st.plotly_chart(fig_gauge, width="stretch")

        with c_col:
            with st.container(border=True, key="card_disp_cons"):
                comp_df = pd.DataFrame(
                    [
                        {
                            "Model": r.model_name.replace(" Tuned", ""),
                            "Status": "Terlambat" if r.predicted_class == 1 else "Tepat Waktu",
                            "Prob_Delay": round(r.delay_probability * 100, 1),
                        }
                        for r in all_results
                    ]
                )
                fig_cons = px.bar(
                    comp_df,
                    x="Prob_Delay",
                    y="Model",
                    orientation="h",
                    color="Status",
                    text="Prob_Delay",
                    color_discrete_map={"Terlambat": COLOR_DELAY, "Tepat Waktu": COLOR_SAFE},
                    labels={"Prob_Delay": "P(Terlambat) %", "Model": ""},
                )
                fig_cons.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
                fig_cons.update_xaxes(range=[0, 118])
                fig_cons.update_layout(showlegend=False)
                _style_fig(fig_cons, height=265, title="Konsensus 3 Model ML")
                st.plotly_chart(fig_cons, width="stretch")

    # Row 2: Full-Width Symmetric CSS Grid for Risk Factor Attribution
    st.write("")
    with st.container(border=True, key="card_disp_drivers"):
        st.markdown("##### :material/troubleshoot: Diagnosis Faktor Pemicu Risiko")
        pill_labels = {
            "danger": "Risiko Tinggi",
            "warning": "Perlu Pantauan",
            "safe": "Kondisi Aman",
            "neutral": "Standar",
        }
        drivers_cards_html = "".join(
            f'<div class="driver-card {d["level"]}">'
            f'<div class="driver-top">'
            f'<span class="driver-head">{d["faktor"]}</span>'
            f'<span class="driver-pill {d["level"]}">{pill_labels.get(d["level"], "Standar")}</span>'
            f"</div>"
            f'<div class="driver-body">{d["penjelasan"]}</div>'
            f"</div>"
            for d in diagnostics
        )
        st.markdown(
            clean_html(f'<div class="drivers-grid">{drivers_cards_html}</div>'),
            unsafe_allow_html=True,
        )

    # Row 3: Full-Width What-If Route Cards & Sensitivity Simulator
    st.write("")
    with st.container(border=True, key="card_disp_whatif"):
        w1, w2, w3 = st.tabs(
            [
                ":material/alt_route: Simulasi Alternatif Jalur Kirim",
                ":material/trending_up: Kurva Sensitivitas Diskon",
                ":material/data_object: Vektor Input Pipeline (11 Fitur)",
            ]
        )

        with w1:
            routes_df = simulate_route_alternatives(
                selected_model,
                raw_input,
                pipeline=pipelines[selected_model],
                threshold=th_val,
            )
            mode_short = {
                "Flight": "Udara (Flight)",
                "Ship": "Laut (Ship)",
                "Road": "Darat (Road)",
            }
            rc1, rc2 = st.columns([1.35, 0.95], gap="medium", vertical_alignment="center")
            with rc1:
                route_cards_list: list[str] = []
                for _, r_row in routes_df.iterrows():
                    m_code = str(r_row["Mode_of_Shipment"])
                    r_prob = float(r_row["Probabilitas_Terlambat_Pct"])
                    r_lvl = str(r_row["Tingkat_Risiko"])
                    is_cur = bool(r_row["Is_Current"])
                    r_clr = (
                        COLOR_DELAY
                        if r_lvl == "Tinggi"
                        else (COLOR_WARN if r_lvl == "Sedang" else COLOR_SAFE)
                    )
                    r_tier = (
                        "Delayed • Tinggi"
                        if r_lvl == "Tinggi"
                        else ("At Risk • Sedang" if r_lvl == "Sedang" else "On Time • Rendah")
                    )
                    cur_cls = " active-route" if is_cur else ""
                    cur_pill = '<span class="route-active-pill">Aktif</span>' if is_cur else ""
                    route_cards_list.append(
                        f'<div class="route-alt-card{cur_cls}">'
                        f'<div>'
                        f'<div class="route-alt-head">'
                        f'<span class="route-alt-mode">{mode_short.get(m_code, m_code)}</span>'
                        f"{cur_pill}"
                        f"</div>"
                        f'<div style="font-family:\'Manrope\',sans-serif; font-size:1.58rem; font-weight:800; color:{r_clr}; line-height:1.15; margin-bottom:4px;">{r_prob:.1f}%</div>'
                        f'<div style="font-size:0.74rem; font-weight:700; color:{r_clr}; margin-bottom:8px;">{r_tier}</div>'
                        f"</div>"
                        f'<div style="font-size:0.75rem; color:var(--text-muted); line-height:1.42; border-top:1px solid var(--border); padding-top:7px;">{r_row["Rekomendasi"]}</div>'
                        f"</div>"
                    )
                st.markdown(
                    clean_html(f'<div class="routes-grid">{"".join(route_cards_list)}</div>'),
                    unsafe_allow_html=True,
                )

            with rc2:
                fig_rt = px.bar(
                    routes_df,
                    x="Mode_of_Shipment",
                    y="Probabilitas_Terlambat_Pct",
                    color="Tingkat_Risiko",
                    text="Probabilitas_Terlambat_Pct",
                    color_discrete_map={"Tinggi": COLOR_DELAY, "Sedang": COLOR_WARN, "Rendah": COLOR_SAFE},
                    labels={"Mode_of_Shipment": "Jalur Kirim", "Probabilitas_Terlambat_Pct": "Risiko (%)"},
                )
                fig_rt.update_traces(texttemplate="%{text:.1f}%", textposition="outside", width=0.48)
                fig_rt.update_yaxes(range=[0, 116])
                fig_rt.update_layout(showlegend=False)
                _style_fig(fig_rt, height=225, title=f"Perbandingan Risiko Jalur ({selected_model})")
                st.plotly_chart(fig_rt, width="stretch")

        with w2:
            sens_df = simulate_discount_sensitivity(
                selected_model,
                raw_input,
                pipeline=pipelines[selected_model],
            )
            fig_sens = go.Figure()
            fig_sens.add_trace(
                go.Scatter(
                    x=sens_df["Discount_offered"],
                    y=sens_df["Probabilitas_Terlambat_Pct"],
                    mode="lines+markers",
                    name="Risiko Terlambat (%)",
                    line={"color": COLOR_PRIMARY, "width": 3},
                    marker={"size": 7},
                )
            )
            fig_sens.add_vline(
                x=discount_offered,
                line_dash="dash",
                line_color=COLOR_DELAY,
                annotation_text=f"Diskon Aktif ({discount_offered}%)",
            )
            fig_sens.update_xaxes(title="Besar Diskon Promo (%)")
            fig_sens.update_yaxes(title="Probabilitas Terlambat (%)", range=[0, 106])
            _style_fig(fig_sens, height=280, title=f"Kurva Respons Diskon terhadap Risiko ({selected_model})")
            st.plotly_chart(fig_sens, width="stretch")

        with w3:
            st.dataframe(prepared_df, width="stretch", hide_index=True)
