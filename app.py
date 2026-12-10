"""PackTrack: Platform Prediksi Risiko Keterlambatan Pengiriman Paket.

Entrypoint utama aplikasi web berbasis Streamlit dengan Unified SaaS Navbar,
6 modul interaktif (dimulai dari ``Beranda``), dan Full-Bleed Website Footer.
"""

from __future__ import annotations

import streamlit as st

from src.ui.analytics import render_analytics_view
from src.ui.dispatch import render_dispatch_view
from src.ui.home import render_home_view
from src.ui.lab import render_lab_view
from src.ui.manifest import render_manifest_view
from src.ui.specs import render_specs_view
from src.ui.styles import (
    COLOR_DELAY,
    COLOR_SAFE,
    COLOR_WARN,
    NAV_ITEMS,
    SVG_BRAND,
    clean_html,
    get_custom_css,
    get_theme_mode,
    sync_native_streamlit_theme,
    toggle_theme_mode,
)


# ---------------------------------------------------------------------------
# Unified SaaS Website Navbar (Brand + Spaced Pill Menu + Theme Toggle)
# ---------------------------------------------------------------------------
def render_top_shell() -> str:
    mode = get_theme_mode()
    if st.session_state.get("nav_active_view") not in NAV_ITEMS:
        st.session_state["nav_active_view"] = "home"

    with st.container(border=True, key="site_navbar"):
        brand_col, nav_col, theme_col = st.columns(
            [1.18, 3.60, 0.66],
            gap="medium",
            vertical_alignment="center",
        )
        with brand_col:
            st.markdown(
                clean_html(
                    f"""
                    <div class="nav-brand-wrap">
                        <div class="brand-icon-box">{SVG_BRAND}</div>
                        <div>
                            <div class="brand-name-row">
                                <span class="brand-name">PackTrack</span>
                                <span class="brand-tag-pill">ML</span>
                            </div>
                            <div class="brand-tagline">
                                <span class="sys-dot"></span>Prediksi Risiko Pengiriman
                            </div>
                        </div>
                    </div>
                    """
                ),
                unsafe_allow_html=True,
            )

        with nav_col:
            selected = st.segmented_control(
                "Navigasi Website",
                options=list(NAV_ITEMS.keys()),
                selection_mode="single",
                format_func=lambda k: NAV_ITEMS[k],
                label_visibility="collapsed",
                width="stretch",
                key="nav_active_view",
            )

        with theme_col:
            st.button(
                "Light" if mode == "dark" else "Dark",
                icon=":material/light_mode:" if mode == "dark" else ":material/dark_mode:",
                on_click=toggle_theme_mode,
                width="stretch",
                key="btn_theme_toggle",
                help="Beralih antara tampilan Mode Gelap dan Mode Terang.",
            )

    return selected or "home"


# ---------------------------------------------------------------------------
# Full-Bleed 4-Column Enterprise Website Footer
# ---------------------------------------------------------------------------
def render_site_footer() -> None:
    st.markdown(
        clean_html(
            f"""
            <div class="site-footer" role="contentinfo">
                <div class="footer-inner">
                    <div class="footer-grid">
                        <div>
                            <div class="brand-name-row">
                                <div class="brand-icon-box" style="width:32px; height:32px; border-radius:8px;">{SVG_BRAND}</div>
                                <span class="brand-name" style="font-size:1.06rem;">PackTrack</span>
                                <span class="brand-tag-pill">Logistics ML</span>
                            </div>
                            <p class="footer-brand-desc">
                                Sistem prediksi dini risiko keterlambatan pengiriman paket e-commerce
                                berbasis Supervised Machine Learning untuk membantu penyaringan prioritas
                                resi di gudang sebelum armada berangkat.
                            </p>
                            <span class="footer-status-pill">
                                <span class="sys-dot"></span>Mesin Inferensi Aktif &bull; Scikit-Learn 1.7.1
                            </span>
                        </div>
                        <div>
                            <div class="footer-col-title">Modul Platform</div>
                            <div class="footer-stack">
                                <div class="footer-item">Beranda &amp; Uji Cepat 10 Detik</div>
                                <div class="footer-item">Cek Risiko Paket &amp; Simulasi Jalur</div>
                                <div class="footer-item">Scanner Manifest CSV Gudang</div>
                                <div class="footer-item">Analitik 10.999 Data Pengiriman</div>
                            </div>
                        </div>
                        <div>
                            <div class="footer-col-title">Model &amp; Evaluasi</div>
                            <div class="footer-stack">
                                <div class="footer-item">Random Forest Tuned (Utama)</div>
                                <div class="footer-item">Linear SVM Tuned (Pembanding)</div>
                                <div class="footer-item">Decision Tree Tuned (Pembanding)</div>
                                <div class="footer-item">Simulator Decision Threshold</div>
                            </div>
                        </div>
                        <div>
                            <div class="footer-col-title">Kategori Status Risiko</div>
                            <div class="footer-stack">
                                <div class="footer-item"><span class="st-dot" style="background:{COLOR_SAFE}; margin:0;"></span>On Time (Rendah &lt;40%)</div>
                                <div class="footer-item"><span class="st-dot" style="background:{COLOR_WARN}; margin:0;"></span>At Risk (Sedang 40-69%)</div>
                                <div class="footer-item"><span class="st-dot" style="background:{COLOR_DELAY}; margin:0;"></span>Delayed (Tinggi &gt;=70%)</div>
                                <div class="footer-item" style="font-size:0.75rem; color:var(--text-dim); margin-top:2px;">Dataset: Kaggle Shipping (Split 80:20)</div>
                            </div>
                        </div>
                    </div>
                    <div class="footer-bottom">
                        <div>&copy; 2026 PackTrack. Sistem Prediksi Risiko Keterlambatan Pengiriman Paket.</div>
                        <div>Proyek Pembelajaran Mesin RA &bull; Python, Scikit-Learn &amp; Streamlit</div>
                    </div>
                </div>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Entrypoint
# ---------------------------------------------------------------------------
def main() -> None:
    st.set_page_config(
        page_title="PackTrack | Prediksi Risiko Keterlambatan Pengiriman",
        page_icon=":material/deployed_code:",
        layout="wide",
        initial_sidebar_state="collapsed",
    )
    st.markdown(get_custom_css(), unsafe_allow_html=True)
    sync_native_streamlit_theme()

    active_view = render_top_shell()

    if active_view == "home":
        render_home_view()
    elif active_view == "dispatch":
        render_dispatch_view()
    elif active_view == "manifest":
        render_manifest_view()
    elif active_view == "analytics":
        render_analytics_view()
    elif active_view == "lab":
        render_lab_view()
    else:
        render_specs_view()

    render_site_footer()


if __name__ == "__main__":
    main()
