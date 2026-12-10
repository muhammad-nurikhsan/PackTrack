"""Design system: Modern Industrial Graphite + Muted Orange palette, SVGs & Plotly helpers."""

from __future__ import annotations

from typing import Any

import plotly.graph_objects as go
import streamlit as st

# ---------------------------------------------------------------------------
# Modern Industrial Palette: Graphite + Muted Orange & ML Status Colors
# ---------------------------------------------------------------------------
COLOR_PRIMARY = "#E58542"   # Signal Muted Orange (10-15% primary highlight & CTA)
COLOR_SOFT_ORANGE = "#F2B379"
COLOR_SAFE = "#3EAB7B"      # On Time (Tepat waktu)
COLOR_WARN = "#E5A443"      # At Risk (Berisiko terlambat)
COLOR_DELAY = "#E06358"     # Delayed (Terlambat)
COLOR_INDIGO = "#6894C7"    # Secondary analytical series
COLOR_SLATE = "#828D99"     # Neutral reference

MODEL_COLORS: dict[str, str] = {
    "Random Forest Tuned": "#E58542",
    "SVM Tuned": "#3EAB7B",
    "Decision Tree Tuned": "#6894C7",
}

MODEL_SHORT_LABELS: dict[str, str] = {
    "Random Forest Tuned": "RF Tuned",
    "SVM Tuned": "SVM Tuned",
    "Decision Tree Tuned": "DT Tuned",
}

MODE_DISPLAY: dict[str, str] = {
    "Flight": "Udara • Air Freight (Flight)",
    "Ship": "Laut • Sea Freight (Ship)",
    "Road": "Darat • Linehaul (Road)",
}

IMPORTANCE_DISPLAY: dict[str, str] = {
    "low": "Reguler (low)",
    "medium": "Menengah (medium)",
    "high": "Prioritas Kritis (high)",
}

GENDER_DISPLAY: dict[str, str] = {
    "F": "Perempuan (F)",
    "M": "Laki-laki (M)",
}

NAV_ITEMS: dict[str, str] = {
    "home": ":material/home: Beranda",
    "dispatch": ":material/local_shipping: Cek Paket",
    "manifest": ":material/inventory_2: Manifest",
    "analytics": ":material/monitoring: Analitik",
    "lab": ":material/tune: Evaluasi",
    "specs": ":material/info: Tentang",
}

SVG_BRAND = (
    '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="var(--accent)" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/>'
    '<path d="m3.3 7 8.7 5 8.7-5"/><path d="M12 22V12"/></svg>'
)

SVG_ARROW = (
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="var(--text-dim)" '
    'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
)

SVG_ALERT = (
    '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/>'
    '<path d="M12 9v4"/><path d="M12 17h.01"/></svg>'
)

SVG_CHECK = (
    '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M20 6 9 17l-5-5"/></svg>'
)

TEAM_MEMBERS: tuple[dict[str, str], ...] = (
    {
        "initials": "MN",
        "name": "Muhammad Nurikhsan",
        "nim": "123140057",
        "role": "Preprocessing Pipeline & Feature Engineering",
        "accent": "#E38B48",
    },
    {
        "initials": "RI",
        "name": "Refi Ikhsanti",
        "nim": "123140126",
        "role": "Model Evaluation & Metrics Analysis",
        "accent": "#729BCB",
    },
    {
        "initials": "CS",
        "name": "Choirunnisa Syawaldina",
        "nim": "123140136",
        "role": "Web Platform Architecture & ML Integration",
        "accent": "#55A982",
    },
    {
        "initials": "KL",
        "name": "Keira Lakeisha Fachra Fuady",
        "nim": "123140142",
        "role": "Model Training & Hyperparameter Tuning",
        "accent": "#E6AD55",
    },
    {
        "initials": "AW",
        "name": "Aryasatya Widyatna Akbar",
        "nim": "123140164",
        "role": "Dataset Curation & Exploratory Data Analysis",
        "accent": "#E16F64",
    },
)

THEME_PALETTES: dict[str, dict[str, str]] = {
    "dark": {
        "bg_app": "#13171C",          # Deep Obsidian Graphite
        "bg_card": "#1D2229",         # Crisp Charcoal Card Surface
        "bg_subcard": "#171B21",      # Clean recessed sub-card surface
        "bg_elevated": "#242B33",     # Input & pill-track surface
        "bg_subtle": "#191E24",
        "bg_topbar": "#1D2229",
        "bg_footer": "#0F1216",
        "bg_menu": "#1D2229",
        "border": "#323B46",
        "border_input": "#3C4653",
        "text_primary": "#EDF0F3",
        "text_body": "#CED5DC",
        "text_muted": "#94A0AD",
        "text_dim": "#7B8794",
        "accent": "#E58542",
        "accent_strong": "#F2B379",
        "accent_soft": "rgba(229, 133, 66, 0.14)",
        "accent_border": "rgba(229, 133, 66, 0.42)",
        "btn_primary_text": "#13171C",
        "btn_primary_grad": "linear-gradient(135deg, #EE9352 0%, #D9722B 100%)",
        "btn_primary_hover": "linear-gradient(135deg, #F5A86E 0%, #E58542 100%)",
        "badge_delay_bg": "rgba(224, 99, 88, 0.16)",
        "badge_delay_text": "#F59C94",
        "badge_delay_border": "rgba(224, 99, 88, 0.45)",
        "badge_safe_bg": "rgba(62, 171, 123, 0.16)",
        "badge_safe_text": "#79D4AC",
        "badge_safe_border": "rgba(62, 171, 123, 0.45)",
        "badge_warn_bg": "rgba(229, 164, 67, 0.16)",
        "badge_warn_text": "#F5C67E",
        "badge_warn_border": "rgba(229, 164, 67, 0.45)",
        "shadow_sm": "0 4px 16px rgba(6, 8, 11, 0.32)",
        "shadow_md": "0 16px 38px rgba(6, 8, 11, 0.62)",
        "plot_template": "plotly_dark",
        "plot_bg": "rgba(23, 27, 33, 0.65)",
        "plot_font": "#CED5DC",
        "plot_title": "#EDF0F3",
        "gauge_bg": "#171B21",
        "gauge_border": "#323B46",
        "gauge_threshold": "#EDF0F3",
        "avatar_bg": "#171B21",
        "code_bg": "#171B21",
        "code_text": "#F2B379",
        "hero_glow": "rgba(229, 133, 66, 0.10)",
        "grid_line": "rgba(255, 255, 255, 0.028)",
        "surface_inset": "inset 0 1px 0 rgba(255, 255, 255, 0.045)",
    },
    "light": {
        "bg_app": "#F7F7F5",          # Soft Porcelain Alabaster (warm yet crisp, never muddy!)
        "bg_card": "#FFFFFF",         # Pure Crisp White card surface
        "bg_subcard": "#F8F9FB",      # Clean Pearl Slate sub-card surface (high legibility!)
        "bg_elevated": "#F2F4F7",     # Clean architectural input & tab-track surface
        "bg_subtle": "#ECEEF2",
        "bg_topbar": "#FFFFFF",
        "bg_footer": "#EFEFEA",       # Architectural Soft Stone footer band
        "bg_menu": "#FFFFFF",
        "border": "#E2E6EC",          # Clean Crisp Slate hairline border
        "border_input": "#CFD6E0",
        "text_primary": "#14181F",    # Deep Obsidian Ink
        "text_body": "#333B48",
        "text_muted": "#5E6877",
        "text_dim": "#7B8494",
        "accent": "#DC6B27",          # Clean Signal Terracotta Orange
        "accent_strong": "#E58542",
        "accent_soft": "rgba(220, 107, 39, 0.10)",
        "accent_border": "rgba(220, 107, 39, 0.34)",
        "btn_primary_text": "#FFFFFF",
        "btn_primary_grad": "linear-gradient(135deg, #E57A38 0%, #CC5F1D 100%)",
        "btn_primary_hover": "linear-gradient(135deg, #EE8B4D 0%, #DC6B27 100%)",
        "badge_delay_bg": "rgba(224, 99, 88, 0.11)",
        "badge_delay_text": "#B9382F",
        "badge_delay_border": "rgba(224, 99, 88, 0.36)",
        "badge_safe_bg": "rgba(62, 171, 123, 0.11)",
        "badge_safe_text": "#1B7A53",
        "badge_safe_border": "rgba(62, 171, 123, 0.36)",
        "badge_warn_bg": "rgba(229, 164, 67, 0.14)",
        "badge_warn_text": "#9A5E10",
        "badge_warn_border": "rgba(229, 164, 67, 0.40)",
        "shadow_sm": "0 2px 10px rgba(15, 23, 42, 0.04)",
        "shadow_md": "0 12px 30px rgba(15, 23, 42, 0.09)",
        "plot_template": "plotly_white",
        "plot_bg": "rgba(248, 249, 251, 0.85)",
        "plot_font": "#333B48",
        "plot_title": "#14181F",
        "gauge_bg": "#F2F4F7",
        "gauge_border": "#E2E6EC",
        "gauge_threshold": "#14181F",
        "avatar_bg": "#F8F9FB",
        "code_bg": "#FFF6EE",
        "code_text": "#B85518",
        "hero_glow": "rgba(220, 107, 39, 0.07)",
        "grid_line": "rgba(20, 24, 31, 0.032)",
        "surface_inset": "inset 0 1px 0 rgba(255, 255, 255, 0.90)",
    },
}


def get_theme_mode() -> str:
    """Return active theme mode ('dark' or 'light'), synced with st.context.theme."""
    if "ui_theme" not in st.session_state:
        ctx_type = getattr(getattr(st.context, "theme", None), "type", None)
        st.session_state["ui_theme"] = "light" if ctx_type == "light" else "dark"
    mode = str(st.session_state.get("ui_theme", "dark")).lower()
    return "light" if mode == "light" else "dark"


def get_active_palette() -> dict[str, str]:
    """Return the semantic color dictionary for the active theme."""
    return THEME_PALETTES[get_theme_mode()]


def toggle_theme_mode() -> None:
    """Switch between Dark Mode and Light Mode."""
    st.session_state["ui_theme"] = "light" if get_theme_mode() == "dark" else "dark"


def navigate_to(view_key: str) -> None:
    """Programmatically switch active top-bar page (used by Beranda CTA buttons)."""
    if view_key in NAV_ITEMS:
        st.session_state["nav_active_view"] = view_key


def sync_native_streamlit_theme() -> None:
    """Sync Streamlit's native React Emotion theme (for <canvas> DataFrames & sliders)."""
    target_mode = get_theme_mode()
    ctx_type = getattr(getattr(st.context, "theme", None), "type", None)
    if ctx_type == target_mode:
        return

    target_label = "Light" if target_mode == "light" else "Dark"
    st.html(
        f"""
        <span class="pt-theme-sync" data-target="{target_label}"></span>
        <script>
        (function() {{
            try {{
                const target = "{target_label}";
                const key = "__pt_synced_theme";
                if (window[key] === target) return;

                const menuBtn = document.querySelector('[data-testid="stMainMenuButton"]');
                if (!menuBtn) return;

                if (menuBtn.getAttribute('aria-expanded') !== 'true') {{
                    menuBtn.click();
                }}

                let tries = 0;
                const timer = setInterval(() => {{
                    tries += 1;
                    const item = document.querySelector('[data-testid="stMainMenuItem-theme-' + target + '"]');
                    if (item) {{
                        clearInterval(timer);
                        window[key] = target;
                        if (item.getAttribute('aria-checked') !== 'true') {{
                            item.click();
                        }} else if (menuBtn.getAttribute('aria-expanded') === 'true') {{
                            menuBtn.click();
                        }}
                    }} else if (tries >= 15) {{
                        clearInterval(timer);
                        if (menuBtn.getAttribute('aria-expanded') === 'true') {{
                            menuBtn.click();
                        }}
                    }}
                }}, 25);
            }} catch (e) {{}}
        }})();
        </script>
        """,
        unsafe_allow_javascript=True,
    )


def get_custom_css(theme_mode: str | None = None) -> str:
    """Generate theme-aware stylesheet (Graphite + Muted Orange, Manrope + Inter)."""
    mode = theme_mode if theme_mode in THEME_PALETTES else get_theme_mode()
    p = THEME_PALETTES[mode]

    return f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Manrope:wght@600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap');

:root {{
    --bg-app: {p["bg_app"]};
    --bg-card: {p["bg_card"]};
    --bg-subcard: {p["bg_subcard"]};
    --bg-elevated: {p["bg_elevated"]};
    --bg-subtle: {p["bg_subtle"]};
    --bg-topbar: {p["bg_topbar"]};
    --bg-footer: {p["bg_footer"]};
    --bg-menu: {p["bg_menu"]};
    --border: {p["border"]};
    --border-input: {p["border_input"]};
    --text-primary: {p["text_primary"]};
    --text-body: {p["text_body"]};
    --text-muted: {p["text_muted"]};
    --text-dim: {p["text_dim"]};
    --accent: {p["accent"]};
    --accent-strong: {p["accent_strong"]};
    --accent-soft: {p["accent_soft"]};
    --accent-border: {p["accent_border"]};
    --btn-primary-text: {p["btn_primary_text"]};
    --btn-primary-grad: {p["btn_primary_grad"]};
    --btn-primary-hover: {p["btn_primary_hover"]};
    --badge-delay-bg: {p["badge_delay_bg"]};
    --badge-delay-text: {p["badge_delay_text"]};
    --badge-delay-border: {p["badge_delay_border"]};
    --badge-safe-bg: {p["badge_safe_bg"]};
    --badge-safe-text: {p["badge_safe_text"]};
    --badge-safe-border: {p["badge_safe_border"]};
    --badge-warn-bg: {p["badge_warn_bg"]};
    --badge-warn-text: {p["badge_warn_text"]};
    --badge-warn-border: {p["badge_warn_border"]};
    --shadow-sm: {p["shadow_sm"]};
    --shadow-md: {p["shadow_md"]};
    --avatar-bg: {p["avatar_bg"]};
    --code-bg: {p["code_bg"]};
    --code-text: {p["code_text"]};
    --hero-glow: {p["hero_glow"]};
    --grid-line: {p["grid_line"]};
    --surface-inset: {p["surface_inset"]};
    --status-safe: #55A982;
    --status-warn: #E6AD55;
    --status-delay: #E16F64;
    --status-transit: #729BCB;
    --status-pending: #89939D;
}}

/* Global App Canvas & Ambient Architectural Spotlight */
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
.stApp {{
    background-color: var(--bg-app) !important;
    background-image: radial-gradient(960px 400px at 76% -5%, var(--hero-glow), transparent 65%) !important;
    background-attachment: fixed !important;
    color: var(--text-primary) !important;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    overflow-x: hidden !important;
}}
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3,
[data-testid="stMarkdownContainer"] h4,
[data-testid="stMarkdownContainer"] h5,
[data-testid="stMarkdownContainer"] h6 {{
    font-family: 'Manrope', sans-serif !important;
    color: var(--text-primary) !important;
    letter-spacing: -0.02em;
}}
[data-testid="stMetricValue"],
[data-testid="stWidgetLabel"] p {{
    color: var(--text-primary) !important;
}}
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMetricLabel"] p {{
    color: var(--text-body) !important;
}}
[data-testid="stCaptionContainer"] p {{
    color: var(--text-muted) !important;
}}
[data-testid="stMarkdownContainer"] code {{
    background-color: var(--code-bg) !important;
    color: var(--code-text) !important;
    border: 1px solid var(--border) !important;
    border-radius: 6px !important;
    padding: 0.12rem 0.42rem !important;
}}

/* DataFrame Wrapper, Element Toolbar & Zero-Height Sync Frame */
[data-testid="stDataFrame"] {{
    border-color: var(--border) !important;
    border-radius: 11px !important;
}}
[data-testid="stElementToolbar"],
[data-testid="stElementToolbar"] > div {{
    background-color: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    color: var(--text-body) !important;
}}
[data-testid="stElementToolbarButton"],
[data-testid="stElementToolbarButton"] svg {{
    color: var(--text-body) !important;
}}
[data-testid="stElementContainer"]:has(.pt-theme-sync) {{
    position: fixed !important;
    top: -9999px !important;
    left: -9999px !important;
    width: 0 !important;
    height: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
    overflow: hidden !important;
}}

/* Hide sidebar/deploy visually while keeping stMainMenuButton mounted off-screen */
[data-testid="stSidebar"],
[data-testid="collapsedControl"],
[data-testid="stAppDeployButton"] {{
    display: none !important;
}}
[data-testid="stToolbar"],
[data-testid="stMainMenuPopover"] {{
    opacity: 0 !important;
    pointer-events: none !important;
    position: fixed !important;
    top: -9999px !important;
    left: -9999px !important;
}}
header[data-testid="stHeader"] {{
    background: transparent !important;
    height: 0.4rem !important;
}}
footer:not(.site-footer) {{
    visibility: hidden;
}}

.block-container {{
    max-width: 1360px;
    padding-top: 0.9rem;
    padding-bottom: 2.2rem;
    padding-left: clamp(1rem, 2.5vw, 2.2rem) !important;
    padding-right: clamp(1rem, 2.5vw, 2.2rem) !important;
}}

/* Bordered Containers (st.container(border=True, key="card_*")) & Expanders */
[class*="st-key-card_"] {{
    background-color: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 16px !important;
    box-shadow: var(--shadow-sm), var(--surface-inset) !important;
    transition: border-color 0.18s ease, box-shadow 0.18s ease !important;
}}
[class*="st-key-card_bento_"]:hover {{
    border-color: var(--accent-border) !important;
}}
[data-testid="stExpander"] {{
    background-color: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 13px !important;
    box-shadow: var(--shadow-sm) !important;
}}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p,
[data-testid="stExpander"] summary svg {{
    color: var(--text-primary) !important;
    font-family: 'Manrope', sans-serif !important;
    font-weight: 600 !important;
}}
hr {{
    border-color: var(--border) !important;
}}

/* Recessed Pill SaaS Tabs (Streamlit 1.68 React Aria div[data-testid="stTab"] + BaseWeb) */
div[data-baseweb="tab-list"],
[data-testid="stTabs"] [role="tablist"] {{
    background-color: var(--bg-elevated) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 5px !important;
    gap: 6px !important;
    margin-bottom: 0.75rem !important;
}}
div[data-baseweb="tab-highlight"],
div[data-baseweb="tab-border"],
[data-testid="stTabs"] [role="tablist"]::after,
[data-testid="stTab"] .react-aria-SelectionIndicator {{
    display: none !important;
}}
button[data-baseweb="tab"],
[data-testid="stTab"] {{
    color: var(--text-muted) !important;
    font-family: 'Manrope', sans-serif !important;
    font-size: 0.82rem !important;
    font-weight: 600 !important;
    height: auto !important;
    border-radius: 8px !important;
    padding: 0.42rem 0.95rem !important;
    margin: 0 !important;
    border: 1px solid transparent !important;
    background: transparent !important;
    transition: all 0.15s ease !important;
}}
[data-testid="stTab"] p,
[data-testid="stTab"] span {{
    color: inherit !important;
}}
button[data-baseweb="tab"]:hover,
[data-testid="stTab"]:hover,
[data-testid="stTab"][data-hovered] {{
    color: var(--text-primary) !important;
    background: var(--bg-card) !important;
}}
button[data-baseweb="tab"][aria-selected="true"],
[data-testid="stTab"][aria-selected="true"],
[data-testid="stTab"][data-selected] {{
    color: var(--accent) !important;
    background: var(--bg-card) !important;
    border: 1px solid var(--accent-border) !important;
    font-weight: 700 !important;
    box-shadow: var(--shadow-sm) !important;
}}

/* Streamlit 1.68 React Aria Segmented Control Pills (stButtonGroup) */
[data-testid="stButtonGroup"] [role="radiogroup"],
[data-testid="stButtonGroup"] > div:last-child {{
    gap: 6px !important;
}}
[data-testid="stButtonGroup"] button[data-variant="segmented_control"] {{
    background: var(--bg-card) !important;
    border-color: var(--border-input) !important;
    border-radius: 9px !important;
    margin-right: 0 !important;
    color: var(--text-body) !important;
    font-family: 'Manrope', sans-serif !important;
    font-weight: 600 !important;
    transition: background-color 0.15s ease, color 0.15s ease, border-color 0.15s ease !important;
}}
[data-testid="stButtonGroup"] button[data-variant="segmented_control"] p,
[data-testid="stButtonGroup"] button[data-variant="segmented_control"] span {{
    color: inherit !important;
}}
[data-testid="stButtonGroup"] button[data-variant="segmented_control"]:hover,
[data-testid="stButtonGroup"] button[data-variant="segmented_control"][data-hovered] {{
    background: var(--accent-soft) !important;
    border-color: var(--accent) !important;
    color: var(--text-primary) !important;
}}
[data-testid="stButtonGroup"] button[data-variant="segmented_control"][data-selected] {{
    background: var(--accent-soft) !important;
    border-color: var(--accent) !important;
    color: var(--accent) !important;
    font-weight: 700 !important;
}}

/* Tactile Hover, Active & Focus Feedback for Buttons */
div.stButton > button,
div.stDownloadButton > button,
div[data-testid="stPopover"] > div > button {{
    transition: all 0.16s cubic-bezier(0.4, 0, 0.2, 1) !important;
    font-family: 'Manrope', sans-serif !important;
    font-weight: 600 !important;
    min-height: 2.5rem !important;
}}
div.stButton > button[kind="secondary"],
div.stButton > button[kind="secondary"]:focus,
div.stButton > button[kind="secondary"]:focus-visible,
div.stDownloadButton > button[kind="secondary"],
div.stDownloadButton > button[kind="secondary"]:focus,
div[data-testid="stPopover"] > div > button {{
    background: var(--bg-card) !important;
    border: 1px solid var(--border-input) !important;
    color: var(--text-primary) !important;
    box-shadow: none !important;
}}
div.stButton > button[kind="secondary"] p,
div.stButton > button[kind="secondary"] span,
div.stDownloadButton > button[kind="secondary"] p,
div.stDownloadButton > button[kind="secondary"] span {{
    color: inherit !important;
}}
div.stButton > button[kind="secondary"]:hover,
div.stDownloadButton > button[kind="secondary"]:hover,
div[data-testid="stPopover"] > div > button:hover {{
    border-color: var(--accent) !important;
    background: var(--accent-soft) !important;
    color: var(--accent) !important;
    transform: translateY(-1px);
    box-shadow: var(--shadow-sm) !important;
}}
div.stButton > button[kind="primary"],
div.stButton > button[kind="primary"]:focus,
div.stButton > button[kind="primary"]:focus-visible,
div.stDownloadButton > button[kind="primary"],
div.stDownloadButton > button[kind="primary"]:focus {{
    background: var(--btn-primary-grad) !important;
    border: 1px solid var(--accent) !important;
    color: var(--btn-primary-text) !important;
    font-weight: 700 !important;
    box-shadow: var(--shadow-sm) !important;
}}
div.stButton > button[kind="primary"] p,
div.stButton > button[kind="primary"] span,
div.stDownloadButton > button[kind="primary"] p,
div.stDownloadButton > button[kind="primary"] span {{
    color: var(--btn-primary-text) !important;
}}
div.stButton > button[kind="primary"]:hover,
div.stDownloadButton > button[kind="primary"]:hover {{
    background: var(--btn-primary-hover) !important;
    transform: translateY(-1px);
}}
div.stButton > button:active,
div.stDownloadButton > button:active,
div[data-testid="stPopover"] > div > button:active {{
    transform: translateY(0px) !important;
}}

/* Streamlit 1.68 React Aria Selectbox, NumberInput, TextInput & MultiSelect */
[data-testid="stSelectbox"] div:has(> input),
[data-testid="stNumberInputContainer"],
[data-testid="stTextInputRootElement"] div:has(> [data-testid="stTextInputField"]),
[data-testid="stMultiSelect"] div:has(> [data-testid="stMultiSelectTagsContainer"]) {{
    background-color: var(--bg-elevated) !important;
    border-color: var(--border-input) !important;
    color: var(--text-primary) !important;
    transition: border-color 0.16s ease, box-shadow 0.16s ease, background-color 0.16s ease !important;
}}
[data-testid="stSelectbox"] div:has(> input):hover,
[data-testid="stNumberInputContainer"]:hover,
[data-testid="stTextInputRootElement"] div:has(> [data-testid="stTextInputField"]):hover,
[data-testid="stMultiSelect"] div:has(> [data-testid="stMultiSelectTagsContainer"]):hover {{
    border-color: var(--accent) !important;
}}
[data-testid="stSelectbox"] div:has(> input):focus-within,
[data-testid="stNumberInputContainer"]:focus-within,
[data-testid="stTextInputRootElement"] div:has(> [data-testid="stTextInputField"]):focus-within,
[data-testid="stMultiSelect"] div:has(> [data-testid="stMultiSelectTagsContainer"]):focus-within {{
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px var(--accent-soft) !important;
}}
[data-testid="stMultiSelectTagsContainer"] [data-tag] {{
    background-color: var(--accent-soft) !important;
    border: 1px solid var(--accent-border) !important;
    color: var(--accent) !important;
}}
[data-testid="stMultiSelectTagsContainer"] [data-tag] * {{
    color: var(--accent) !important;
}}
[data-testid="stSelectbox"] input,
[data-testid="stSelectbox"] button,
[data-testid="stSelectbox"] svg,
[data-testid="stNumberInputField"],
[data-testid="stTextInputField"],
[data-testid="stMultiSelect"] input,
[data-testid="stMultiSelect"] button,
[data-testid="stMultiSelect"] svg {{
    color: var(--text-primary) !important;
    background-color: transparent !important;
}}
[data-testid="stNumberInputStepDown"],
[data-testid="stNumberInputStepUp"] {{
    color: var(--text-body) !important;
    background-color: transparent !important;
}}
[data-testid="stNumberInputStepDown"]:hover,
[data-testid="stNumberInputStepUp"]:hover {{
    background-color: var(--accent-soft) !important;
    color: var(--accent) !important;
}}

/* Floating Virtual Dropdowns (Selectbox & MultiSelect) */
[data-testid="stSelectboxVirtualDropdown"],
[data-testid="stMultiSelectDropdown"],
div[data-baseweb="popover"],
div[data-testid="stPopoverBody"] {{
    background-color: var(--bg-menu) !important;
    border: 1px solid var(--border-input) !important;
    border-radius: 12px !important;
    box-shadow: var(--shadow-md) !important;
}}
[data-testid="stSelectboxVirtualDropdown"] [role="option"],
[data-testid="stSelectboxVirtualDropdown"] [role="option"] *,
[data-testid="stMultiSelectDropdown"] [role="option"],
[data-testid="stMultiSelectDropdown"] [role="option"] * {{
    color: var(--text-body) !important;
}}
[data-testid="stSelectboxVirtualDropdown"] [role="option"][data-hovered] [data-item-hl],
[data-testid="stSelectboxVirtualDropdown"] [role="option"][data-focused] [data-item-hl],
[data-testid="stSelectboxVirtualDropdown"] [role="option"][aria-selected="true"] [data-item-hl],
[data-testid="stMultiSelectDropdown"] [role="option"][data-hovered] [data-item-hl],
[data-testid="stMultiSelectDropdown"] [role="option"][data-focused] [data-item-hl] {{
    background-color: var(--accent-soft) !important;
}}
[data-testid="stSelectboxVirtualDropdown"] [role="option"][aria-selected="true"],
[data-testid="stSelectboxVirtualDropdown"] [role="option"][aria-selected="true"] * {{
    color: var(--accent) !important;
    font-weight: 600 !important;
}}

/* Compact Seamless Single-Row File Uploader */
[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] {{
    display: flex !important;
    flex-direction: row !important;
    align-items: center !important;
    justify-content: space-between !important;
    gap: 12px !important;
    min-height: 2.55rem !important;
    padding: 0.32rem 0.75rem !important;
    background-color: var(--bg-elevated) !important;
    border: 1px dashed var(--accent-border) !important;
    border-radius: 10px !important;
    transition: border-color 0.16s ease, background-color 0.16s ease !important;
}}
[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"]:hover {{
    border-color: var(--accent) !important;
    background-color: var(--accent-soft) !important;
}}
[data-testid="stFileUploaderDropzoneInstructions"] > div {{
    display: none !important;
}}
[data-testid="stFileUploaderDropzoneInstructions"]::before {{
    content: "Tarik file .csv ke sini atau klik tombol pilih file (10 kolom fitur)";
    font-size: 0.79rem;
    font-weight: 500;
    color: var(--text-muted);
}}
[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] button {{
    min-height: 1.95rem !important;
    padding: 0.2rem 0.75rem !important;
    font-size: 0.78rem !important;
    border-radius: 7px !important;
    background: var(--bg-card) !important;
    color: var(--text-primary) !important;
    border: 1px solid var(--border-input) !important;
}}

.drawer-sep {{
    border-top: 1px solid var(--border);
    margin: 0.55rem 0 0.65rem 0;
}}

/* Top SaaS Brand Shell + Exact 66px Height Parity Theme Switcher Button */
/* Unified SaaS Website Navbar (Brand + Inline Menu + Compact Theme Toggle) */
.st-key-site_navbar {{
    background: var(--bg-topbar) !important;
    border: 1px solid var(--border) !important;
    border-radius: 16px !important;
    padding: 0.45rem 1.05rem !important;
    margin-bottom: 0.75rem !important;
    box-shadow: var(--shadow-sm), var(--surface-inset) !important;
}}
[data-testid="stMarkdownContainer"]:has(.nav-brand-wrap) {{
    margin: 0 !important;
}}
.nav-brand-wrap {{
    display: flex;
    align-items: center;
    gap: 11px;
    padding: 2px 0;
}}
.brand-icon-box {{
    display: flex;
    align-items: center;
    justify-content: center;
    width: 38px;
    height: 38px;
    flex-shrink: 0;
    border-radius: 10px;
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
}}
.brand-name-row {{
    display: flex;
    align-items: center;
    gap: 7px;
}}
.brand-name {{
    font-family: 'Manrope', sans-serif;
    font-size: 1.12rem;
    font-weight: 800;
    color: var(--text-primary);
    letter-spacing: -0.025em;
    line-height: 1.1;
}}
.brand-tag-pill {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.62rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--accent);
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
    padding: 1px 6px;
    border-radius: 5px;
}}
.brand-tagline {{
    font-size: 0.72rem;
    color: var(--text-muted);
    font-weight: 500;
    margin-top: 2px;
    display: flex;
    align-items: center;
    gap: 6px;
}}
.sys-dot {{
    display: inline-block;
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #55A982;
    box-shadow: 0 0 7px #55A982;
}}

/* Inline Website Navigation Links inside Navbar (Generous Gap Between Pills) */
.st-key-nav_active_view [data-testid="stButtonGroup"] {{
    background: var(--bg-elevated) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 4px 6px !important;
}}
.st-key-nav_active_view [data-testid="stButtonGroup"] [role="radiogroup"],
.st-key-nav_active_view [data-testid="stButtonGroup"] > div:last-child {{
    gap: 8px !important;
}}
.st-key-nav_active_view [data-testid="stButtonGroup"] button[data-variant="segmented_control"] {{
    background: transparent !important;
    border: 1px solid transparent !important;
    border-radius: 8px !important;
    margin-right: 0 !important;
    margin-left: 0 !important;
    color: var(--text-muted) !important;
    font-family: 'Manrope', sans-serif !important;
    font-size: 0.79rem !important;
    font-weight: 600 !important;
    min-height: 2.1rem !important;
    padding: 0.25rem 0.68rem !important;
    white-space: nowrap !important;
    box-shadow: none !important;
}}
.st-key-nav_active_view [data-testid="stButtonGroup"] button[data-variant="segmented_control"]:hover,
.st-key-nav_active_view [data-testid="stButtonGroup"] button[data-variant="segmented_control"][data-hovered] {{
    background: var(--bg-card) !important;
    border-color: transparent !important;
    color: var(--text-primary) !important;
}}
.st-key-nav_active_view [data-testid="stButtonGroup"] button[data-variant="segmented_control"][data-selected] {{
    background: var(--bg-card) !important;
    border: 1px solid var(--accent-border) !important;
    color: var(--accent) !important;
    font-weight: 700 !important;
    box-shadow: var(--shadow-sm) !important;
}}

/* Compact Sleek Theme Switcher inside Navbar */
.st-key-btn_theme_toggle button,
.st-key-btn_theme_toggle button:focus,
.st-key-btn_theme_toggle button:focus-visible {{
    height: 38px !important;
    min-height: 38px !important;
    max-height: 38px !important;
    box-sizing: border-box !important;
    border-radius: 10px !important;
    background: var(--bg-elevated) !important;
    border: 1px solid var(--border) !important;
    color: var(--text-primary) !important;
    font-size: 0.80rem !important;
    font-weight: 700 !important;
    margin: 0 !important;
    padding: 0 0.75rem !important;
}}
.st-key-btn_theme_toggle button:hover {{
    border-color: var(--accent) !important;
    background: var(--accent-soft) !important;
    color: var(--accent) !important;
}}

/* Signature Architectural Hero Stage on Beranda */
.st-key-hero_stage {{
    background-color: var(--bg-card) !important;
    background-image:
        radial-gradient(560px circle at 88% 16%, var(--accent-soft), transparent 68%),
        linear-gradient(to right, var(--grid-line) 1px, transparent 1px),
        linear-gradient(to bottom, var(--grid-line) 1px, transparent 1px) !important;
    background-size: 100% 100%, 34px 34px, 34px 34px !important;
    border: 1px solid var(--border) !important;
    border-radius: 20px !important;
    padding: 1.85rem 2.1rem !important;
    box-shadow: var(--shadow-sm), var(--surface-inset) !important;
}}
.hero-pill {{
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-family: 'Manrope', sans-serif;
    font-size: 0.71rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--accent);
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
    padding: 5px 13px;
    border-radius: 999px;
    margin-bottom: 1rem;
}}
.hero-pill-dot {{
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--accent);
}}
.hero-h1 {{
    font-family: 'Manrope', sans-serif;
    font-size: clamp(1.65rem, 2.55vw, 2.26rem);
    font-weight: 800;
    color: var(--text-primary);
    line-height: 1.18;
    letter-spacing: -0.03em;
    margin: 0 0 0.95rem 0;
}}
.hero-accent {{
    color: var(--accent);
}}
.hero-lead {{
    font-size: 0.97rem;
    color: var(--text-body);
    line-height: 1.68;
    margin: 0 0 1.25rem 0;
    max-width: 58ch;
}}
.hero-proof-row {{
    display: flex;
    flex-wrap: nowrap;
    align-items: center;
    gap: 14px;
    margin-top: 1.05rem;
    padding-top: 0.9rem;
    border-top: 1px solid var(--border);
    overflow-x: auto;
}}
.hero-proof-item {{
    display: inline-flex;
    align-items: center;
    gap: 5px;
    font-size: 0.75rem;
    font-weight: 600;
    color: var(--text-muted);
    white-space: nowrap;
    flex-shrink: 0;
}}

/* Floating SaaS Telemetry Window Mockup (Right Column of Hero) */
.telemetry-win {{
    background: var(--bg-elevated);
    border: 1px solid var(--border);
    border-radius: 16px;
    overflow: hidden;
    box-shadow: var(--shadow-md);
}}
.telemetry-topbar {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0.65rem 1rem;
    background: var(--bg-topbar);
    border-bottom: 1px solid var(--border);
}}
.win-dots {{
    display: flex;
    align-items: center;
    gap: 6px;
}}
.win-dot {{
    width: 9px;
    height: 9px;
    border-radius: 50%;
}}
.win-title {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.69rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    color: var(--text-muted);
    text-transform: uppercase;
}}
.win-status {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.66rem;
    font-weight: 700;
    color: #55A982;
    background: rgba(85, 169, 130, 0.14);
    border: 1px solid rgba(85, 169, 130, 0.4);
    padding: 2px 8px;
    border-radius: 999px;
}}
.telemetry-body {{
    padding: 1.1rem 1.15rem;
}}
.ov-metrics-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    margin-bottom: 0.9rem;
}}
.ov-box {{
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 11px;
    padding: 0.7rem 0.8rem;
}}
.ov-k {{
    font-size: 0.67rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--text-muted);
    margin-bottom: 0.2rem;
}}
.ov-v {{
    font-family: 'Manrope', sans-serif;
    font-size: 1.32rem;
    font-weight: 800;
    color: var(--text-primary);
    line-height: 1.15;
}}
.ov-sub {{
    font-size: 0.69rem;
    color: var(--text-dim);
    margin-top: 2px;
}}
.telemetry-sample {{
    background: var(--bg-card);
    border: 1px solid var(--accent-border);
    border-radius: 12px;
    padding: 0.9rem 1rem;
}}
.sample-head {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.45rem;
}}
.sample-route {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    font-weight: 600;
    color: var(--text-body);
}}
.sample-meter-track {{
    width: 100%;
    height: 8px;
    background: var(--bg-elevated);
    border-radius: 999px;
    overflow: hidden;
    margin: 0.55rem 0;
    border: 1px solid var(--border);
}}
.sample-meter-fill {{
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #55A982 0%, #E6AD55 48%, #E38B48 75%, #E16F64 100%);
}}
.ov-status-strip {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    gap: 8px;
    margin-top: 0.85rem;
    padding-top: 0.7rem;
    border-top: 1px solid var(--border);
    font-size: 0.71rem;
    font-weight: 600;
    color: var(--text-muted);
}}
.st-dot {{
    display: inline-block;
    width: 7px;
    height: 7px;
    border-radius: 50%;
    margin-right: 5px;
}}

/* Enterprise 4-Column Capability & Trust Ribbon */
.metrics-ribbon {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    margin: 0.95rem 0 1.4rem 0;
}}
.ribbon-cell {{
    display: flex;
    align-items: center;
    gap: 13px;
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 0.95rem 1.15rem;
    box-shadow: var(--shadow-sm);
}}
.ribbon-icon {{
    width: 40px;
    height: 40px;
    flex-shrink: 0;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: var(--bg-elevated);
    border: 1px solid var(--border);
    color: var(--accent);
}}
.ribbon-val {{
    font-family: 'Manrope', sans-serif;
    font-size: 1.24rem;
    font-weight: 800;
    color: var(--text-primary);
    line-height: 1.15;
}}
.ribbon-lbl {{
    font-size: 0.76rem;
    color: var(--text-muted);
    margin-top: 2px;
}}

/* Live Quick Simulator Result Banner on Beranda (Clean Gap Above Action Button) */
.quicksim-result {{
    background: var(--bg-elevated);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.05rem 1.25rem;
    margin-bottom: 0.85rem !important;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}}
.qs-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin-bottom: 0.55rem;
}}
.qs-prob {{
    font-family: 'Manrope', sans-serif;
    font-size: 2.05rem;
    font-weight: 800;
    line-height: 1.05;
    letter-spacing: -0.02em;
}}
.qs-track {{
    width: 100%;
    height: 9px;
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 999px;
    overflow: hidden;
    margin: 0.55rem 0 0.65rem 0;
}}
.qs-fill {{
    height: 100%;
    border-radius: 999px;
    transition: width 0.25s ease;
}}

/* Before vs After Editorial Cards & Bento Feature Cards */
.compare-card {{
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 1.25rem 1.35rem;
    height: 100%;
    box-shadow: var(--shadow-sm);
}}
.compare-card.proactive {{
    border-color: var(--accent-border);
    background-image: radial-gradient(380px circle at 95% 10%, var(--accent-soft), transparent 70%);
}}
.compare-tag {{
    display: inline-block;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    padding: 3px 9px;
    border-radius: 6px;
    margin-bottom: 0.55rem;
}}
.bento-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0.65rem;
}}
.bento-icon {{
    width: 38px;
    height: 38px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
    color: var(--accent);
}}
.bento-num {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.71rem;
    font-weight: 700;
    color: var(--text-dim);
    letter-spacing: 0.06em;
}}
.guide-title {{
    font-family: 'Manrope', sans-serif;
    font-size: 1.06rem;
    font-weight: 800;
    color: var(--text-primary);
    margin-bottom: 0.35rem;
}}
.guide-desc {{
    font-size: 0.84rem;
    color: var(--text-body);
    line-height: 1.58;
}}
.bento-bullets {{
    list-style: none;
    padding: 0;
    margin: 0.65rem 0 0.85rem 0;
    border-top: 1px solid var(--border);
    padding-top: 0.6rem;
}}
.bento-bullets li {{
    font-size: 0.77rem;
    color: var(--text-muted);
    margin-bottom: 0.28rem;
    display: flex;
    align-items: center;
    gap: 7px;
}}
.bento-dot {{
    width: 5px;
    height: 5px;
    border-radius: 50%;
    background: var(--accent);
    flex-shrink: 0;
}}

/* Enterprise Page Section Headers */
.sec-head {{
    margin: 0.55rem 0 1.05rem 0;
    padding-bottom: 0.75rem;
    border-bottom: 1px solid var(--border);
}}
.sec-eyebrow {{
    display: inline-block;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--accent);
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
    padding: 2px 9px;
    border-radius: 6px;
    margin-bottom: 0.42rem;
}}
.sec-title {{
    font-family: 'Manrope', sans-serif;
    font-size: clamp(1.24rem, 1.85vw, 1.52rem);
    font-weight: 800;
    color: var(--text-primary);
    letter-spacing: -0.025em;
    margin: 0 0 0.22rem 0;
}}
.sec-desc {{
    font-size: 0.89rem;
    color: var(--text-muted);
    margin: 0;
}}

/* Responsive Stat Cards Grid */
.stats-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(215px, 1fr));
    gap: 14px;
    margin: 0.15rem 0 0.35rem 0;
}}
.stat-card {{
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.05rem 1.2rem;
    height: 100%;
    box-sizing: border-box;
    position: relative;
    overflow: hidden;
    box-shadow: var(--shadow-sm), var(--surface-inset);
}}
.stat-card::before {{
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
    background: var(--accent-bar, var(--accent));
}}
.stat-head-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0.38rem;
}}
.stat-label {{
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--text-muted);
}}
.stat-indicator {{
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--accent-bar, var(--accent));
    opacity: 0.85;
}}
.stat-val {{
    font-family: 'Manrope', sans-serif;
    font-size: 1.64rem;
    font-weight: 800;
    color: var(--text-primary);
    line-height: 1.18;
    letter-spacing: -0.02em;
    margin-bottom: 0.28rem;
}}
.stat-sub {{
    font-size: 0.77rem;
    color: var(--text-dim);
}}

/* Digital Waybill Card */
.waybill {{
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.2rem 1.35rem;
    margin-bottom: 0.9rem;
    box-shadow: var(--shadow-sm);
}}
.waybill-head {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-bottom: 0.82rem;
    margin-bottom: 0.9rem;
    border-bottom: 1px solid var(--border);
}}
.waybill-id {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.81rem;
    font-weight: 600;
    color: var(--text-muted);
    letter-spacing: 0.05em;
}}
.badge-delay {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    padding: 5px 11px;
    border-radius: 999px;
    color: var(--badge-delay-text);
    background: var(--badge-delay-bg);
    border: 1px solid var(--badge-delay-border);
}}
.badge-safe {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    padding: 5px 11px;
    border-radius: 999px;
    color: var(--badge-safe-text);
    background: var(--badge-safe-bg);
    border: 1px solid var(--badge-safe-border);
}}
.badge-warn {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    padding: 5px 11px;
    border-radius: 999px;
    color: var(--badge-warn-text);
    background: var(--badge-warn-bg);
    border: 1px solid var(--badge-warn-border);
}}
.waybill-corridor {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    background: var(--bg-subcard);
    border: 1px solid var(--border);
    border-radius: 11px;
    padding: 0.82rem 1.05rem;
    margin-bottom: 0.88rem;
}}
.corridor-k {{
    font-size: 0.68rem;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: var(--text-dim);
    margin-bottom: 2px;
}}
.corridor-v {{
    font-family: 'Manrope', sans-serif;
    font-size: 1.0rem;
    font-weight: 700;
    color: var(--text-primary);
}}
.waybill-specs {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(105px, 1fr));
    gap: 8px;
}}
.spec-box {{
    background: var(--bg-subcard);
    border: 1px solid var(--border);
    border-radius: 9px;
    padding: 0.55rem 0.7rem;
}}
.spec-k {{
    font-size: 0.67rem;
    text-transform: uppercase;
    color: var(--text-dim);
    letter-spacing: 0.05em;
}}
.spec-v {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.87rem;
    font-weight: 600;
    color: var(--text-primary);
    margin-top: 2px;
}}
.sla-banner {{
    margin-top: 0.85rem;
    padding: 0.62rem 0.9rem;
    border-radius: 9px;
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
    font-size: 0.81rem;
    color: var(--text-body);
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    justify-content: space-between;
    align-items: center;
}}

/* Risk Driver Cards & What-If Corridor Cards (Symmetric Responsive CSS Grids) */
.drivers-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(245px, 1fr));
    gap: 14px;
    padding: 0.35rem 0 0.35rem 0;
}}
.driver-card {{
    position: relative;
    background: var(--bg-subcard);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 0.95rem 1.05rem 0.95rem 1.2rem;
    box-sizing: border-box;
    display: flex;
    flex-direction: column;
    gap: 0.32rem;
    transition: border-color 0.16s ease, box-shadow 0.16s ease;
}}
.driver-card::before {{
    content: "";
    position: absolute;
    left: 0;
    top: 14px;
    bottom: 14px;
    width: 3.5px;
    border-radius: 0 4px 4px 0;
    background: #828D99;
}}
.driver-card.danger::before {{ background: #E06358; }}
.driver-card.warning::before {{ background: #E5A443; }}
.driver-card.safe::before {{ background: #3EAB7B; }}
.driver-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
}}
.driver-pill {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.63rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    padding: 2px 8px;
    border-radius: 999px;
    flex-shrink: 0;
}}
.driver-pill.danger {{
    color: var(--badge-delay-text);
    background: var(--badge-delay-bg);
    border: 1px solid var(--badge-delay-border);
}}
.driver-pill.warning {{
    color: var(--badge-warn-text);
    background: var(--badge-warn-bg);
    border: 1px solid var(--badge-warn-border);
}}
.driver-pill.safe {{
    color: var(--badge-safe-text);
    background: var(--badge-safe-bg);
    border: 1px solid var(--badge-safe-border);
}}
.driver-pill.neutral {{
    color: var(--text-muted);
    background: var(--bg-elevated);
    border: 1px solid var(--border);
}}
.driver-head {{
    font-family: 'Manrope', sans-serif;
    font-size: 0.88rem;
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1.3;
}}
.driver-body {{
    font-size: 0.79rem;
    color: var(--text-muted);
    line-height: 1.52;
}}

.routes-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(165px, 1fr));
    gap: 12px;
    padding: 0.2rem 0;
}}
.route-alt-card {{
    background: var(--bg-subcard);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 0.95rem 1rem;
    box-sizing: border-box;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}}
.route-alt-card.active-route {{
    border-color: var(--accent-border);
    background-image: radial-gradient(240px circle at 92% 12%, var(--accent-soft), transparent 72%);
}}
.route-alt-head {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    margin-bottom: 0.45rem;
}}
.route-alt-mode {{
    font-family: 'Manrope', sans-serif;
    font-size: 0.92rem;
    font-weight: 800;
    color: var(--text-primary);
}}
.route-active-pill {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.63rem;
    font-weight: 700;
    text-transform: uppercase;
    color: var(--accent);
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
    padding: 2px 7px;
    border-radius: 999px;
}}

/* Pipeline Architecture Cards Grid */
.pipes-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(225px, 1fr));
    gap: 14px;
    margin-bottom: 0.4rem;
}}
.pipe-card {{
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 13px;
    padding: 1.05rem 1.15rem;
    box-sizing: border-box;
    box-shadow: var(--shadow-sm);
}}
.pipe-num {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.71rem;
    font-weight: 700;
    color: var(--accent);
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 0.28rem;
}}
.pipe-title {{
    font-family: 'Manrope', sans-serif;
    font-size: 0.96rem;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 0.28rem;
}}
.pipe-desc {{
    font-size: 0.80rem;
    color: var(--text-muted);
    line-height: 1.5;
}}

/* Team Profile Cards */
.team-head-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin-bottom: 0.75rem;
}}
.team-title {{
    font-family: 'Manrope', sans-serif;
    font-size: 1.0rem;
    font-weight: 700;
    color: var(--text-primary);
}}
.team-class-pill {{
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    color: var(--accent);
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
    padding: 4px 11px;
    border-radius: 999px;
}}
.team-card {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding: 0.68rem 0.85rem;
    margin-bottom: 0.55rem;
    background: var(--bg-elevated);
    border: 1px solid var(--border);
    border-radius: 11px;
    transition: border-color 0.18s ease, transform 0.18s ease;
}}
.team-card:hover {{
    border-color: var(--accent);
}}
.team-left {{
    display: flex;
    align-items: center;
    gap: 12px;
    min-width: 0;
}}
.team-avatar {{
    flex-shrink: 0;
    width: 38px;
    height: 38px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.80rem;
    font-weight: 700;
    color: var(--m-accent, var(--accent));
    background: var(--avatar-bg);
    border: 1px solid var(--m-accent, var(--accent));
}}
.team-name {{
    font-family: 'Manrope', sans-serif;
    font-size: 0.88rem;
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1.25;
}}
.team-role {{
    font-size: 0.75rem;
    color: var(--text-muted);
    line-height: 1.35;
}}
.team-nim {{
    flex-shrink: 0;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.74rem;
    font-weight: 600;
    color: var(--text-body);
    background: var(--bg-card);
    border: 1px solid var(--border);
    padding: 4px 9px;
    border-radius: 7px;
}}

/* Full-Bleed Edge-to-Edge Enterprise Website Footer */
.site-footer {{
    width: 100vw;
    position: relative;
    left: 50%;
    right: 50%;
    margin-left: -50vw;
    margin-right: -50vw;
    margin-top: 3.2rem;
    margin-bottom: -2.4rem;
    padding: 2.5rem 2.2rem 1.75rem 2.2rem;
    box-sizing: border-box;
    background: var(--bg-footer);
    border-top: 1px solid var(--border);
}}
.footer-inner {{
    max-width: 1330px;
    margin: 0 auto;
}}
.footer-grid {{
    display: grid;
    grid-template-columns: 1.65fr 1fr 1fr 1.15fr;
    gap: 32px;
    padding-bottom: 1.5rem;
    border-bottom: 1px solid var(--border);
}}
.footer-brand-desc {{
    font-size: 0.81rem;
    color: var(--text-muted);
    line-height: 1.65;
    max-width: 40ch;
    margin: 0.55rem 0 0.85rem 0;
}}
.footer-status-pill {{
    display: inline-flex;
    align-items: center;
    gap: 7px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.70rem;
    font-weight: 600;
    color: var(--text-body);
    background: var(--bg-card);
    border: 1px solid var(--border);
    padding: 4px 11px;
    border-radius: 999px;
}}
.footer-col-title {{
    font-family: 'Manrope', sans-serif;
    font-size: 0.73rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--text-primary);
    margin-bottom: 0.75rem;
}}
.footer-stack {{
    display: flex;
    flex-direction: column;
    gap: 0.48rem;
}}
.footer-item {{
    font-size: 0.81rem;
    color: var(--text-muted);
    line-height: 1.45;
    margin: 0;
    padding: 0;
    display: flex;
    align-items: center;
    gap: 7px;
}}
.footer-bottom {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    padding-top: 1.1rem;
    font-size: 0.76rem;
    color: var(--text-dim);
}}
/* Multi-Breakpoint Responsive System (Laptop 125%-150% DPI, Tablet/Split-Screen & Mobile) */
@media (max-width: 1180px) {{
    .st-key-site_navbar [data-testid="stHorizontalBlock"] {{
        flex-wrap: wrap !important;
        gap: 10px !important;
    }}
    .st-key-nav_active_view [data-testid="stButtonGroup"] [role="radiogroup"],
    .st-key-nav_active_view [data-testid="stButtonGroup"] > div:last-child {{
        overflow-x: auto !important;
        scrollbar-width: none !important;
        gap: 6px !important;
    }}
    .metrics-ribbon {{
        grid-template-columns: repeat(2, 1fr);
    }}
    .footer-grid {{
        grid-template-columns: repeat(2, 1fr);
        gap: 24px;
    }}
}}
@media (max-width: 920px) {{
    [data-testid="stHorizontalBlock"] {{
        flex-wrap: wrap !important;
    }}
    [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {{
        flex: 1 1 100% !important;
        width: 100% !important;
        min-width: 100% !important;
    }}
    .st-key-hero_stage {{
        padding: 1.35rem 1.25rem !important;
    }}
    .ov-metrics-grid {{
        grid-template-columns: repeat(3, minmax(90px, 1fr));
    }}
    .hero-proof-row {{
        flex-wrap: wrap;
        gap: 10px;
    }}
}}
@media (max-width: 640px) {{
    .metrics-ribbon,
    .footer-grid,
    .ov-metrics-grid {{
        grid-template-columns: 1fr;
    }}
    .site-footer {{
        padding: 1.8rem 1.2rem 1.4rem 1.2rem;
    }}
    div[data-baseweb="tab-list"],
    [data-testid="stTabs"] [role="tablist"] {{
        overflow-x: auto !important;
    }}
}}
</style>
"""


def clean_html(raw_html: str) -> str:
    """Strip leading indentation and blank lines so CommonMark never parses HTML as <pre><code>."""
    return "\n".join(line.strip() for line in raw_html.splitlines() if line.strip())


def _section_header(eyebrow: str, title: str, desc: str) -> None:
    st.markdown(
        clean_html(
            f"""
            <div class="sec-head">
                <div class="sec-eyebrow">{eyebrow}</div>
                <div class="sec-title">{title}</div>
                <p class="sec-desc">{desc}</p>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )


def _stat_card(label: str, value: str, sub: str, accent: str = COLOR_PRIMARY) -> str:
    return (
        f'<div class="stat-card" style="--accent-bar: {accent};">'
        f'<div class="stat-head-row">'
        f'<div class="stat-label">{label}</div>'
        f'<span class="stat-indicator"></span>'
        f"</div>"
        f'<div class="stat-val">{value}</div>'
        f'<div class="stat-sub">{sub}</div>'
        f"</div>"
    )


def _stat_grid(cards: list[str]) -> str:
    """Wrap KPI stat cards in a single responsive equal-height CSS Grid."""
    return clean_html(f'<div class="stats-grid">{"".join(cards)}</div>')


def _style_fig(fig: go.Figure, height: int = 350, title: str | None = None) -> go.Figure:
    p = get_active_palette()
    layout_cfg: dict[str, Any] = {
        "template": p["plot_template"],
        "paper_bgcolor": "rgba(0,0,0,0)",
        "plot_bgcolor": p["plot_bg"],
        "height": height,
        "margin": {"l": 18, "r": 18, "t": 44 if title else 20, "b": 20},
        "font": {"family": "Inter, sans-serif", "color": p["plot_font"], "size": 12},
    }
    if title:
        layout_cfg["title"] = {
            "text": title,
            "font": {"family": "Manrope, sans-serif", "size": 14, "color": p["plot_title"]},
        }
    fig.update_layout(**layout_cfg)
    fig.update_xaxes(automargin=True)
    fig.update_yaxes(automargin=True)
    return fig
