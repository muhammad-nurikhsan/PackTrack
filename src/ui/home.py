"""View 0 (Beranda): Streamlined SaaS landing page, live quick-check & module directory."""

from __future__ import annotations

import streamlit as st

from src.inference import DEFAULT_MODEL_NAME, predict_shipment, recommended_action
from src.preprocessing import CATEGORICAL_CHOICES, TARGET_COLUMN
from src.ui.data import _init_state, get_all_models, get_dataset, get_metrics
from src.ui.styles import (
    COLOR_DELAY,
    COLOR_SAFE,
    COLOR_WARN,
    MODE_DISPLAY,
    SVG_ALERT,
    SVG_CHECK,
    _section_header,
    clean_html,
    navigate_to,
)

# Monochrome Lucide Vector Icons (0% OS Emojis)
_SVG_DB = (
    '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
    '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5V19A9 3 0 0 0 21 19V5"/>'
    '<path d="M3 12A9 3 0 0 0 21 12"/></svg>'
)
_SVG_CPU = (
    '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
    '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/>'
    '<path d="M15 2v2"/><path d="M15 20v2"/><path d="M2 15h2"/><path d="M2 9h2"/>'
    '<path d="M20 15h2"/><path d="M20 9h2"/><path d="M9 2v2"/><path d="M9 20v2"/></svg>'
)
_SVG_LAYERS = (
    '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/>'
    '<path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/>'
    '<path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/></svg>'
)
_SVG_SHIELD = (
    '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/>'
    '<path d="m9 12 2 2 4-4"/></svg>'
)
_SVG_TRUCK = (
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/>'
    '<path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/>'
    '<circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/></svg>'
)
_SVG_SCAN = (
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M3 7V5a2 2 0 0 1 2-2h2"/><path d="M17 3h2a2 2 0 0 1 2 2v2"/>'
    '<path d="M21 17v2a2 2 0 0 1-2 2h-2"/><path d="M7 21H5a2 2 0 0 1-2-2v-2"/>'
    '<path d="M7 12h10"/></svg>'
)
_SVG_CHART = (
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M3 3v18h18"/><path d="m19 9-5 5-4-4-3 3"/></svg>'
)
_SVG_SLIDERS = (
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
    '<line x1="4" x2="4" y1="21" y2="14"/><line x1="4" x2="4" y1="10" y2="3"/>'
    '<line x1="12" x2="12" y1="21" y2="12"/><line x1="12" x2="12" y1="8" y2="3"/>'
    '<line x1="20" x2="20" y1="21" y2="16"/><line x1="20" x2="20" y1="12" y2="3"/>'
    '<line x1="2" x2="6" y1="14" y2="14"/><line x1="10" x2="14" y1="8" y2="8"/>'
    '<line x1="18" x2="22" y1="16" y2="16"/></svg>'
)


def _open_quicksim_in_workbench() -> None:
    """Copy the visitor's Beranda Quick-Check inputs directly into Cek Paket."""
    _init_state()
    st.session_state["selected_preset_id"] = "custom"
    st.session_state["active_awb"] = "AWB-SIMULASI"
    st.session_state["inp_mode"] = st.session_state.get("qs_mode", "Road")
    st.session_state["inp_warehouse"] = st.session_state.get("qs_block", "B")
    st.session_state["inp_weight"] = int(st.session_state.get("qs_weight", 4750))
    st.session_state["inp_discount"] = int(st.session_state.get("qs_discount", 4))
    st.session_state["inp_calls"] = 5
    st.session_state["inp_rating"] = 4
    st.session_state["inp_cost"] = 265
    st.session_state["inp_prior"] = 5
    st.session_state["inp_importance"] = "medium"
    st.session_state["inp_gender"] = "F"
    st.session_state["nav_active_view"] = "dispatch"


def render_home_view() -> None:
    """Render concise, natural Indonesian SaaS landing page."""
    raw_df = get_dataset()
    metrics_df = get_metrics()

    total_pkg = len(raw_df)
    delayed_pkg = int((raw_df[TARGET_COLUMN] == 1).sum())
    ontime_pkg = total_pkg - delayed_pkg
    delayed_pct = delayed_pkg / total_pkg * 100.0
    ontime_pct = ontime_pkg / total_pkg * 100.0
    best_auc = float(metrics_df["roc_auc"].max()) * 100.0

    high_disc_mask = raw_df["Discount_offered"] > 10
    high_disc_count = int(high_disc_mask.sum())
    low_disc_delay_pct = float(raw_df.loc[~high_disc_mask, TARGET_COLUMN].mean() * 100.0)

    # ------------------------------------------------------------------
    # 1. Hero Stage + Executive Dataset Summary Window & Metrics Ribbon
    # ------------------------------------------------------------------
    with st.container(border=True, key="hero_stage"):
        h_left, h_right = st.columns([1.22, 1.0], gap="large", vertical_alignment="center")

        with h_left:
            st.markdown(
                clean_html(
                    f"""
                    <div class="hero-pill">
                        <span class="hero-pill-dot"></span>
                        Sistem Prediksi Risiko Pengiriman E-Commerce
                    </div>
                    <h1 class="hero-h1">
                        Kenali Paket Berisiko <span class="hero-accent">Terlambat</span>
                        Sejak Masih di Gudang.
                    </h1>
                    <p class="hero-lead">
                        <strong>PackTrack</strong> membantu tim operasional gudang memprediksi potensi
                        keterlambatan paket berdasarkan berat barang, jalur pengiriman, blok gudang, dan
                        besaran diskon menggunakan tiga model <em>Machine Learning</em>. Paket berisiko tinggi
                        dapat langsung diprioritaskan sebelum jadwal pengiriman terlewat.
                    </p>
                    """
                ),
                unsafe_allow_html=True,
            )

            cta1, cta2 = st.columns([1.05, 1.15], gap="small")
            with cta1:
                st.button(
                    "Mulai Cek Risiko Paket",
                    icon=":material/local_shipping:",
                    type="primary",
                    width="stretch",
                    key="btn_hero_dispatch",
                    on_click=navigate_to,
                    args=("dispatch",),
                )
            with cta2:
                st.button(
                    "Pindai Manifest CSV (120 Resi)",
                    icon=":material/inventory_2:",
                    type="secondary",
                    width="stretch",
                    key="btn_hero_manifest",
                    on_click=navigate_to,
                    args=("manifest",),
                )

            st.markdown(
                clean_html(
                    f"""
                    <div class="hero-proof-row">
                        <span class="hero-proof-item"><span style="color:{COLOR_SAFE};">{SVG_CHECK}</span>Deteksi Sebelum Kirim</span>
                        <span class="hero-proof-item"><span style="color:{COLOR_SAFE};">{SVG_CHECK}</span>Perbandingan 3 Model ML</span>
                        <span class="hero-proof-item"><span style="color:{COLOR_SAFE};">{SVG_CHECK}</span>Simulasi Rute &amp; CSV</span>
                    </div>
                    """
                ),
                unsafe_allow_html=True,
            )

        with h_right:
            st.markdown(
                clean_html(
                    f"""
                    <div class="telemetry-win">
                        <div class="telemetry-topbar">
                            <div class="win-dots">
                                <span class="win-dot" style="background:{COLOR_DELAY};"></span>
                                <span class="win-dot" style="background:{COLOR_WARN};"></span>
                                <span class="win-dot" style="background:{COLOR_SAFE};"></span>
                            </div>
                            <span class="win-title">Ringkasan Data Historis</span>
                            <span class="win-status">3 Model Siap</span>
                        </div>
                        <div class="telemetry-body">
                            <div class="ov-metrics-grid">
                                <div class="ov-box">
                                    <div class="ov-k">Total Paket</div>
                                    <div class="ov-v">{total_pkg:,}</div>
                                    <div class="ov-sub">Riwayat pengiriman</div>
                                </div>
                                <div class="ov-box">
                                    <div class="ov-k">On Time</div>
                                    <div class="ov-v" style="color:{COLOR_SAFE};">{ontime_pkg:,}</div>
                                    <div class="ov-sub">{ontime_pct:.1f}% tepat jadwal</div>
                                </div>
                                <div class="ov-box">
                                    <div class="ov-k">Delayed</div>
                                    <div class="ov-v" style="color:{COLOR_DELAY};">{delayed_pkg:,}</div>
                                    <div class="ov-sub">{delayed_pct:.1f}% terlambat</div>
                                </div>
                            </div>
                            <div class="telemetry-sample">
                                <div class="sample-head">
                                    <span class="sample-route">POLA UTAMA DATASET KAGGLE</span>
                                    <span style="font-family:'Manrope',sans-serif; font-size:0.80rem; font-weight:800; color:var(--accent);">EFEK DISKON &amp; BERAT</span>
                                </div>
                                <div class="sample-meter-track">
                                    <div class="sample-meter-fill" style="width:{delayed_pct:.1f}%;"></div>
                                </div>
                                <div style="font-size:0.76rem; color:var(--text-muted); line-height:1.5;">
                                    Pada pengiriman normal (diskon &lt;=10%), rasio keterlambatan berada di
                                    <strong>{low_disc_delay_pct:.1f}%</strong> dan ditentukan oleh berat paket serta rasio harga/berat.
                                    Sebaliknya, pada {high_disc_count:,} transaksi promo besar (&gt;10%) di dataset historis,
                                    penumpukan pesanan memicu keterlambatan menyeluruh.
                                </div>
                            </div>
                            <div class="ov-status-strip">
                                <span><span class="st-dot" style="background:{COLOR_SAFE};"></span>On Time (&lt;40%)</span>
                                <span><span class="st-dot" style="background:{COLOR_WARN};"></span>At Risk (40-69%)</span>
                                <span><span class="st-dot" style="background:{COLOR_DELAY};"></span>Delayed (&gt;=70%)</span>
                            </div>
                        </div>
                    </div>
                    """
                ),
                unsafe_allow_html=True,
            )

    st.markdown(
        clean_html(
            f"""
            <div class="metrics-ribbon">
                <div class="ribbon-cell">
                    <div class="ribbon-icon">{_SVG_DB}</div>
                    <div>
                        <div class="ribbon-val">{total_pkg:,} Resi</div>
                        <div class="ribbon-lbl">Dataset pengiriman e-commerce Kaggle</div>
                    </div>
                </div>
                <div class="ribbon-cell">
                    <div class="ribbon-icon">{_SVG_CPU}</div>
                    <div>
                        <div class="ribbon-val">3 Model ML</div>
                        <div class="ribbon-lbl">Random Forest, Linear SVM &amp; Decision Tree</div>
                    </div>
                </div>
                <div class="ribbon-cell">
                    <div class="ribbon-icon">{_SVG_LAYERS}</div>
                    <div>
                        <div class="ribbon-val">11 Fitur Input</div>
                        <div class="ribbon-lbl">10 atribut pengiriman + Cost_per_gram</div>
                    </div>
                </div>
                <div class="ribbon-cell">
                    <div class="ribbon-icon">{_SVG_SHIELD}</div>
                    <div>
                        <div class="ribbon-val">{best_auc:.1f}% ROC-AUC</div>
                        <div class="ribbon-lbl">Skor evaluasi tertinggi pada 2.200 data uji</div>
                    </div>
                </div>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )

    # ------------------------------------------------------------------
    # 2. Interactive 10-Second Live Quick Simulator Right on Beranda
    # ------------------------------------------------------------------
    _section_header(
        "Coba Cepat",
        "Uji Prediksi Risiko Paket dalam 10 Detik",
        "Sesuaikan empat parameter utama di bawah ini untuk melihat estimasi risiko keterlambatan secara langsung.",
    )

    with st.container(border=True, key="card_home_quicksim"):
        qs_ctrl, qs_out = st.columns([1.28, 1.0], gap="large", vertical_alignment="center")

        with qs_ctrl:
            qc1, qc2 = st.columns(2)
            qs_mode = qc1.selectbox(
                "Jalur Pengiriman",
                options=list(CATEGORICAL_CHOICES["Mode_of_Shipment"]),
                index=2,  # Road
                format_func=lambda x: MODE_DISPLAY.get(x, x),
                key="qs_mode",
            )
            qs_block = qc2.selectbox(
                "Blok Gudang Asal",
                options=list(CATEGORICAL_CHOICES["Warehouse_block"]),
                index=1,  # B
                format_func=lambda x: f"Gudang Blok {x}",
                key="qs_block",
            )

            qc3, qc4 = st.columns(2)
            qs_weight = qc3.slider(
                "Berat Paket (gram)",
                min_value=250,
                max_value=7500,
                value=4750,
                step=250,
                key="qs_weight",
            )
            qs_discount = qc4.slider(
                "Diskon Promo (%)",
                min_value=1,
                max_value=65,
                value=4,
                step=1,
                key="qs_discount",
            )

        with qs_out:
            pipelines = get_all_models()
            quick_payload = {
                "Warehouse_block": qs_block,
                "Mode_of_Shipment": qs_mode,
                "Customer_care_calls": 5,
                "Customer_rating": 4,
                "Cost_of_the_Product": 265,
                "Prior_purchases": 5,
                "Product_importance": "medium",
                "Gender": "F",
                "Discount_offered": int(qs_discount),
                "Weight_in_gms": int(qs_weight),
            }
            qs_res = predict_shipment(
                DEFAULT_MODEL_NAME,
                quick_payload,
                pipeline=pipelines[DEFAULT_MODEL_NAME],
            )
            prob_pct = round(qs_res.delay_probability * 100.0, 1)

            if qs_res.risk_level == "Tinggi":
                st_label = "Delayed • Risiko Tinggi"
                st_clr = COLOR_DELAY
                st_badge_cls = "badge-delay"
                st_icn = SVG_ALERT
            elif qs_res.risk_level == "Sedang":
                st_label = "At Risk • Risiko Sedang"
                st_clr = COLOR_WARN
                st_badge_cls = "badge-warn"
                st_icn = SVG_ALERT
            else:
                st_label = "On Time • Risiko Rendah"
                st_clr = COLOR_SAFE
                st_badge_cls = "badge-safe"
                st_icn = SVG_CHECK

            act_txt = recommended_action(qs_res.risk_level, qs_res.predicted_class)

            st.markdown(
                clean_html(
                    f"""
                    <div class="quicksim-result">
                        <div>
                            <div class="qs-top">
                                <span style="font-family:'JetBrains Mono',monospace; font-size:0.72rem; color:var(--text-muted);">Random Forest Tuned</span>
                                <span class="{st_badge_cls}">{st_icn} {st_label}</span>
                            </div>
                            <div style="display:flex; align-items:baseline; justify-content:space-between; margin-top:4px;">
                                <span style="font-size:0.82rem; color:var(--text-body); font-weight:600;">Probabilitas Terlambat</span>
                                <span class="qs-prob" style="color:{st_clr};">{prob_pct:.1f}%</span>
                            </div>
                            <div class="qs-track">
                                <div class="qs-fill" style="width:{min(max(prob_pct, 3.0), 100.0)}%; background:{st_clr};"></div>
                            </div>
                            <div style="font-size:0.80rem; color:var(--text-muted); line-height:1.45;">
                                <strong>Saran Operasional:</strong> {act_txt}
                                (Blok {qs_block} &bull; {qs_weight:,} g &bull; Diskon {qs_discount}%).
                            </div>
                        </div>
                    </div>
                    """
                ),
                unsafe_allow_html=True,
            )
            st.button(
                "Buka Analisis Lengkap & Bandingkan 3 Model",
                icon=":material/arrow_forward:",
                type="primary",
                width="stretch",
                key="btn_qs_open_full",
                on_click=_open_quicksim_in_workbench,
            )

    st.write("")

    # ------------------------------------------------------------------
    # 3. Bento Feature Showcase (4 Core Modules)
    # ------------------------------------------------------------------
    _section_header(
        "Menu Utama Aplikasi",
        "Jelajahi Fitur Operasional & Evaluasi Model",
        "Pilih modul sesuai kebutuhan Anda, mulai dari pemeriksaan resi satuan hingga perbandingan metrik tiga algoritma.",
    )

    b1, b2 = st.columns(2, gap="medium")
    b3, b4 = st.columns(2, gap="medium")

    bento_modules = [
        (
            b1,
            "card_bento_dispatch",
            _SVG_TRUCK,
            "Modul 01 • Prediksi Satuan",
            "Cek Risiko Paket & Simulasi Rute",
            "Periksa satu paket secara rinci lengkap dengan kartu ringkasan resi, indikator probabilitas, dan simulasi pemindahan jalur transportasi.",
            [
                "Perbandingan hasil prediksi dari Random Forest, SVM, dan Decision Tree",
                "Penjelasan faktor pemicu risiko pada spesifikasi paket",
                "Simulasi alternatif jalur Kapal Laut, Pesawat, dan Darat",
            ],
            "Buka Cek Paket",
            ":material/local_shipping:",
            "dispatch",
        ),
        (
            b2,
            "card_bento_manifest",
            _SVG_SCAN,
            "Modul 02 • Pemindaian Massal",
            "Scanner Manifest CSV Gudang",
            "Pindai ratusan daftar paket keluar sekaligus untuk menyaring resi berisiko tinggi yang perlu didahulukan sebelum keberangkatan armada.",
            [
                "Tersedia 120 data sampel siap uji atau unggah file CSV sendiri",
                "Grafik sebaran risiko per Blok Gudang (A-F) dan jalur pengiriman",
                "Filter kategori risiko, pencarian nomor resi, dan unduh hasil CSV",
            ],
            "Buka Manifest",
            ":material/inventory_2:",
            "manifest",
        ),
        (
            b3,
            "card_bento_analytics",
            _SVG_CHART,
            "Modul 03 • Eksplorasi Data",
            "Analitik 10.999 Data Pengiriman",
            "Pelajari karakteristik dataset historis dan pola keterlambatan berdasarkan jalur transportasi, blok gudang, berat barang, serta diskon.",
            [
                "Diagram Sunburst interaktif lintas jalur kirim, gudang, dan prioritas",
                "Distribusi pengaruh diskon >10% serta berat paket terhadap ketepatan waktu",
                "Visualisasi fitur Cost_per_gram dan matriks korelasi antarvariabel",
            ],
            "Buka Analitik",
            ":material/monitoring:",
            "analytics",
        ),
        (
            b4,
            "card_bento_lab",
            _SVG_SLIDERS,
            "Modul 04 • Performa Model",
            "Evaluasi Model & Kalibrasi Threshold",
            "Tinjau hasil pengujian objektif ketiga model klasifikasi pada 2.200 data uji beserta alasan pemilihan model operasional utama.",
            [
                "Tabel perbandingan Accuracy, Precision, Recall, F1-Score, dan ROC-AUC",
                "Simulator interaktif pengaruh perubahan batas keputusan (threshold)",
                "Kurva ROC, Confusion Matrix 3 model, dan Feature Importance Random Forest",
            ],
            "Buka Evaluasi",
            ":material/tune:",
            "lab",
        ),
    ]

    for col, c_key, svg_icn, mod_code, title_txt, desc_txt, bullets, btn_lbl, btn_icn, target_v in bento_modules:
        bullets_html = "".join(
            f'<li><span class="bento-dot"></span><span>{b_txt}</span></li>' for b_txt in bullets
        )
        with col:
            with st.container(border=True, key=c_key):
                st.markdown(
                    clean_html(
                        f"""
                        <div class="bento-top">
                            <div class="bento-icon">{svg_icn}</div>
                            <span class="bento-num">{mod_code}</span>
                        </div>
                        <div class="guide-title">{title_txt}</div>
                        <div class="guide-desc">{desc_txt}</div>
                        <ul class="bento-bullets">{bullets_html}</ul>
                        """
                    ),
                    unsafe_allow_html=True,
                )
                st.button(
                    btn_lbl,
                    icon=btn_icn,
                    type="secondary",
                    width="stretch",
                    key=f"btn_{c_key}",
                    on_click=navigate_to,
                    args=(target_v,),
                )

    st.write("")

    # ------------------------------------------------------------------
    # 4. Concise Visitor FAQ Section
    # ------------------------------------------------------------------
    _section_header(
        "Pertanyaan Umum",
        "Panduan Singkat Membaca Sistem PackTrack",
        "Penjelasan ringkas mengenai fungsi sistem dan arti kategori status risiko.",
    )

    with st.expander(":material/help: Apa perbedaan PackTrack dengan fitur cek resi pelacakan posisi kurir biasa?"):
        st.markdown(
            "Pelacakan resi kurir biasa memberi tahu posisi paket **setelah paket dikirim**. "
            "Sebaliknya, **PackTrack digunakan sebelum paket keluar dari gudang**: memprediksi apakah "
            "sebuah paket berpotensi terlambat berdasarkan data pengirimannya, sehingga tim gudang masih "
            "memiliki waktu untuk mendahulukan proses muat atau memilih jalur pengiriman yang lebih cepat."
        )

    with st.expander(":material/help: Apa arti kategori On Time, At Risk, dan Delayed pada hasil prediksi?"):
        st.markdown(
            "- **On Time (`#55A982`, Risiko Rendah `< 40%`):** Peluang terlambat rendah. Paket aman diproses melalui antrean pengiriman reguler.\n"
            "- **At Risk (`#E6AD55`, Risiko Sedang `40% - 69%`):** Peluang terlambat menengah. Paket perlu pemantauan jadwal agar tidak melewati target waktu.\n"
            "- **Delayed (`#E16F64`, Risiko Tinggi `>= 70%`):** Peluang terlambat tinggi. Paket disarankan masuk antrean prioritas (*fast-track*)."
        )

    with st.expander(":material/help: Mengapa sistem menampilkan tiga model Machine Learning sekaligus?"):
        st.markdown(
            "PackTrack menggunakan **Random Forest Tuned** sebagai model utama karena stabil menangkap interaksi non-linear "
            "dan menyediakan skor kontribusi fitur (*Feature Importance*), serta menyandingkannya dengan **SVM Tuned** dan "
            "**Decision Tree Tuned** sebagai model pembanding agar evaluasi keputusan lebih transparan."
        )
