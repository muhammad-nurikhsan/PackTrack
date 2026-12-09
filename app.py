"""PackTrack — Platform Intelijen Risiko SLA & Keterlambatan Pengiriman.

Entrypoint utama aplikasi web Streamlit yang menghubungkan top-bar shell
dengan 5 modul tampilan di ``src/ui/``.
"""

from __future__ import annotations

import streamlit as st

from src.ui.analytics import render_analytics_view
from src.ui.dispatch import render_dispatch_view
from src.ui.lab import render_lab_view
from src.ui.manifest import render_manifest_view
from src.ui.specs import render_specs_view
from src.ui.styles import (
    NAV_ITEMS,
    SVG_BRAND,
    get_custom_css,
    get_theme_mode,
    sync_native_streamlit_theme,
    toggle_theme_mode,
)

# Top Shell: Brand Header + Theme Toggle + Segmented Navigation Bar
# ---------------------------------------------------------------------------
def render_top_shell() -> str:
    mode = get_theme_mode()
    bar_col, toggle_col = st.columns([5.35, 0.85], vertical_alignment="center")
    with bar_col:
        st.markdown(
            f"""
            <div class="topbar">
                <div class="brand-left">
                    <div class="brand-icon-box">{SVG_BRAND}</div>
                    <div>
                        <div class="brand-name">PackTrack</div>
                        <div class="brand-tagline">Sistem Intelijen Risiko SLA & Pengiriman Logistik</div>
                    </div>
                </div>
                <div class="topbar-badges">
                    <span class="sys-badge"><span class="sys-dot"></span>Mesin Inferensi Aktif</span>
                    <span class="sys-badge">3 Model Terkalibrasi</span>
                    <span class="sys-badge">10.999 Riwayat Resi</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with toggle_col:
        st.button(
            "Light" if mode == "dark" else "Dark",
            icon=":material/light_mode:" if mode == "dark" else ":material/dark_mode:",
            on_click=toggle_theme_mode,
            width="stretch",
            key="btn_theme_toggle",
            help="Beralih antara tampilan Mode Gelap dan Mode Terang.",
        )

    st.write("")
    selected = st.segmented_control(
        "Navigasi Modul",
        options=list(NAV_ITEMS.keys()),
        default="dispatch",
        selection_mode="single",
        format_func=lambda k: NAV_ITEMS[k],
        label_visibility="collapsed",
        width="stretch",
    )
    return selected or "dispatch"


# ---------------------------------------------------------------------------
# Entrypoint
# ---------------------------------------------------------------------------
def main() -> None:
    st.set_page_config(
        page_title="PackTrack — Sistem Intelijen Risiko SLA Logistik",
        page_icon=":material/deployed_code:",
        layout="wide",
        initial_sidebar_state="collapsed",
    )
    st.markdown(get_custom_css(), unsafe_allow_html=True)
    sync_native_streamlit_theme()

    active_view = render_top_shell()

    if active_view == "dispatch":
        render_dispatch_view()
    elif active_view == "manifest":
        render_manifest_view()
    elif active_view == "analytics":
        render_analytics_view()
    elif active_view == "lab":
        render_lab_view()
    else:
        render_specs_view()


if __name__ == "__main__":
    main()
