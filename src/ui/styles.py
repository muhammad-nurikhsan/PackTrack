"""Design system, Dark/Light theme palettes, monochrome SVGs, and Plotly helpers."""

from __future__ import annotations

from typing import Any

import plotly.graph_objects as go
import streamlit as st

# ---------------------------------------------------------------------------
# Color System & Inline Monochrome SVG Icons (Lucide 1.75px stroke, 0% emojis)
# ---------------------------------------------------------------------------
COLOR_DELAY = "#F43F5E"
COLOR_WARN = "#F59E0B"
COLOR_SAFE = "#10B981"
COLOR_PRIMARY = "#38BDF8"
COLOR_INDIGO = "#818CF8"
COLOR_SLATE = "#64748B"

MODEL_COLORS: dict[str, str] = {
    "Random Forest Tuned": "#38BDF8",
    "SVM Tuned": "#10B981",
    "Decision Tree Tuned": "#F59E0B",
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
    "dispatch": ":material/local_shipping: Cek & Simulasi Resi",
    "manifest": ":material/inventory_2: Scanner Manifest",
    "analytics": ":material/monitoring: Analitik Jaringan",
    "lab": ":material/tune: Evaluasi & Threshold Lab",
    "specs": ":material/layers: Arsitektur & Info Sistem",
}

SVG_BRAND = """
<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="var(--accent)"
     stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/>
  <path d="m3.3 7 8.7 5 8.7-5"/>
  <path d="M12 22V12"/>
</svg>
"""

SVG_ARROW = """
<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="var(--text-dim)"
     stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>
</svg>
"""

SVG_ALERT = """
<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor"
     stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/>
  <path d="M12 9v4"/><path d="M12 17h.01"/>
</svg>
"""

SVG_CHECK = """
<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor"
     stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M20 6 9 17l-5-5"/>
</svg>
"""

TEAM_MEMBERS: tuple[dict[str, str], ...] = (
    {
        "initials": "MN",
        "name": "Muhammad Nurikhsan",
        "nim": "123140057",
        "role": "Preprocessing Pipeline & Feature Engineering",
        "accent": "#38BDF8",
    },
    {
        "initials": "RI",
        "name": "Refi Ikhsanti",
        "nim": "123140126",
        "role": "Model Evaluation & Metrics Analysis",
        "accent": "#818CF8",
    },
    {
        "initials": "CS",
        "name": "Choirunnisa Syawaldina",
        "nim": "123140136",
        "role": "Web Platform Architecture & ML Integration",
        "accent": "#10B981",
    },
    {
        "initials": "KL",
        "name": "Keira Lakeisha Fachra Fuady",
        "nim": "123140142",
        "role": "Model Training & Hyperparameter Tuning",
        "accent": "#F59E0B",
    },
    {
        "initials": "AW",
        "name": "Aryasatya Widyatna Akbar",
        "nim": "123140164",
        "role": "Dataset Curation & Exploratory Data Analysis",
        "accent": "#F43F5E",
    },
)

THEME_PALETTES: dict[str, dict[str, str]] = {
    "dark": {
        "bg_app": "#090D16",
        "bg_card": "#111827",
        "bg_elevated": "#0D1320",
        "bg_subtle": "#0B1120",
        "bg_topbar": "rgba(17, 24, 39, 0.88)",
        "bg_menu": "#0F172A",
        "border": "#1F2937",
        "border_input": "#243044",
        "text_primary": "#F8FAFC",
        "text_body": "#CBD5E1",
        "text_muted": "#94A3B8",
        "text_dim": "#64748B",
        "accent": "#38BDF8",
        "accent_strong": "#0EA5E9",
        "accent_soft": "rgba(56, 189, 248, 0.10)",
        "accent_border": "rgba(56, 189, 248, 0.28)",
        "btn_primary_text": "#06101F",
        "btn_primary_grad": "linear-gradient(135deg, #38BDF8 0%, #0EA5E9 100%)",
        "btn_primary_hover": "linear-gradient(135deg, #7DD3FC 0%, #38BDF8 100%)",
        "badge_delay_bg": "rgba(244, 63, 94, 0.14)",
        "badge_delay_text": "#FDA4AF",
        "badge_delay_border": "rgba(244, 63, 94, 0.40)",
        "badge_safe_bg": "rgba(16, 185, 129, 0.14)",
        "badge_safe_text": "#6EE7B7",
        "badge_safe_border": "rgba(16, 185, 129, 0.40)",
        "shadow_sm": "0 4px 12px rgba(2, 6, 23, 0.35)",
        "shadow_md": "0 16px 38px rgba(2, 6, 23, 0.72)",
        "plot_template": "plotly_dark",
        "plot_bg": "rgba(17, 24, 39, 0.55)",
        "plot_font": "#CBD5E1",
        "plot_title": "#F8FAFC",
        "gauge_bg": "#090D16",
        "gauge_border": "#1F2937",
        "gauge_threshold": "#F8FAFC",
        "avatar_bg": "rgba(15, 23, 42, 0.90)",
        "code_bg": "#0D1320",
        "code_text": "#7DD3FC",
    },
    "light": {
        "bg_app": "#F4F7FB",
        "bg_card": "#FFFFFF",
        "bg_elevated": "#F8FAFC",
        "bg_subtle": "#F1F5F9",
        "bg_topbar": "rgba(255, 255, 255, 0.94)",
        "bg_menu": "#FFFFFF",
        "border": "#E2E8F0",
        "border_input": "#CBD5E1",
        "text_primary": "#0F172A",
        "text_body": "#334155",
        "text_muted": "#475569",
        "text_dim": "#64748B",
        "accent": "#0284C7",
        "accent_strong": "#0369A1",
        "accent_soft": "rgba(2, 132, 199, 0.09)",
        "accent_border": "rgba(2, 132, 199, 0.32)",
        "btn_primary_text": "#FFFFFF",
        "btn_primary_grad": "linear-gradient(135deg, #0284C7 0%, #0369A1 100%)",
        "btn_primary_hover": "linear-gradient(135deg, #0EA5E9 0%, #0284C7 100%)",
        "badge_delay_bg": "rgba(225, 29, 72, 0.10)",
        "badge_delay_text": "#BE123C",
        "badge_delay_border": "rgba(225, 29, 72, 0.35)",
        "badge_safe_bg": "rgba(5, 150, 105, 0.10)",
        "badge_safe_text": "#047857",
        "badge_safe_border": "rgba(5, 150, 105, 0.35)",
        "shadow_sm": "0 4px 12px rgba(15, 23, 42, 0.08)",
        "shadow_md": "0 14px 32px rgba(15, 23, 42, 0.14)",
        "plot_template": "plotly_white",
        "plot_bg": "rgba(255, 255, 255, 0.90)",
        "plot_font": "#334155",
        "plot_title": "#0F172A",
        "gauge_bg": "#F8FAFC",
        "gauge_border": "#E2E8F0",
        "gauge_threshold": "#0F172A",
        "avatar_bg": "#F8FAFC",
        "code_bg": "#EFF6FF",
        "code_text": "#0369A1",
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
    """Generate theme-aware stylesheet covering Streamlit widgets and custom cards."""
    mode = theme_mode if theme_mode in THEME_PALETTES else get_theme_mode()
    p = THEME_PALETTES[mode]

    return f"""
<style>
:root {{
    --bg-app: {p["bg_app"]};
    --bg-card: {p["bg_card"]};
    --bg-elevated: {p["bg_elevated"]};
    --bg-subtle: {p["bg_subtle"]};
    --bg-topbar: {p["bg_topbar"]};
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
    --shadow-sm: {p["shadow_sm"]};
    --shadow-md: {p["shadow_md"]};
    --avatar-bg: {p["avatar_bg"]};
    --code-bg: {p["code_bg"]};
    --code-text: {p["code_text"]};
}}

/* Global App Canvas & Base Typography */
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
.stApp {{
    background-color: var(--bg-app) !important;
    color: var(--text-primary) !important;
}}
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3,
[data-testid="stMarkdownContainer"] h4,
[data-testid="stMarkdownContainer"] h5,
[data-testid="stMarkdownContainer"] h6,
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

/* Hide sidebar/deploy visually while keeping stMainMenuButton mounted off-screen for native theme sync */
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
footer {{
    visibility: hidden;
}}

.block-container {{
    max-width: 1360px;
    padding-top: 1.05rem;
    padding-bottom: 2.8rem;
}}

/* Bordered Containers (st.container(border=True, key="card_*")) & Expanders */
[class*="st-key-card_"] {{
    background-color: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 14px !important;
    box-shadow: var(--shadow-sm) !important;
}}
[data-testid="stExpander"] {{
    background-color: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
}}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p,
[data-testid="stExpander"] summary svg {{
    color: var(--text-primary) !important;
}}
hr {{
    border-color: var(--border) !important;
}}

/* Tabs */
button[data-baseweb="tab"] {{
    color: var(--text-muted) !important;
}}
button[data-baseweb="tab"][aria-selected="true"] {{
    color: var(--accent) !important;
}}

/* Streamlit 1.68 React Aria Segmented Control Pills (stButtonGroup) */
[data-testid="stButtonGroup"] button[data-variant="segmented_control"] {{
    background: var(--bg-card) !important;
    border-color: var(--border-input) !important;
    color: var(--text-body) !important;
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

/* Compact Seamless Single-Row File Uploader (Hides '200MB per file • CSV') */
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

/* Slim Inline Drawer Divider */
.drawer-sep {{
    border-top: 1px solid var(--border);
    margin: 0.55rem 0 0.65rem 0;
}}

/* Top SaaS Brand Shell + Exact 66px Height Parity Theme Switcher Button */
[data-testid="stMarkdownContainer"]:has(.topbar) {{
    margin: 0 !important;
}}
.topbar {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 12px;
    height: 66px;
    min-height: 66px;
    box-sizing: border-box;
    padding: 0 1.25rem;
    margin: 0 !important;
    background: var(--bg-topbar);
    border: 1px solid var(--border);
    border-radius: 14px;
    box-shadow: var(--shadow-sm);
}}
.st-key-btn_theme_toggle button,
.st-key-btn_theme_toggle button:focus,
.st-key-btn_theme_toggle button:focus-visible {{
    height: 66px !important;
    min-height: 66px !important;
    max-height: 66px !important;
    box-sizing: border-box !important;
    border-radius: 14px !important;
    background: var(--bg-topbar) !important;
    border: 1px solid var(--border) !important;
    color: var(--text-primary) !important;
    box-shadow: var(--shadow-sm) !important;
    font-size: 0.90rem !important;
    font-weight: 700 !important;
    margin: 0 !important;
}}
.st-key-btn_theme_toggle button:hover {{
    border-color: var(--accent) !important;
    background: var(--accent-soft) !important;
    color: var(--accent) !important;
}}
.brand-left {{
    display: flex;
    align-items: center;
    gap: 12px;
}}
.brand-icon-box {{
    display: flex;
    align-items: center;
    justify-content: center;
    width: 40px;
    height: 40px;
    border-radius: 10px;
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
}}
.brand-name {{
    font-size: 1.16rem;
    font-weight: 800;
    color: var(--text-primary);
    letter-spacing: -0.02em;
    line-height: 1.15;
}}
.brand-tagline {{
    font-size: 0.77rem;
    color: var(--text-muted);
    font-weight: 500;
}}
.topbar-badges {{
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
}}
.sys-badge {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 0.72rem;
    font-weight: 600;
    color: var(--text-body);
    background: var(--bg-subtle);
    border: 1px solid var(--border);
    padding: 5px 11px;
    border-radius: 999px;
}}
.sys-dot {{
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #10B981;
    box-shadow: 0 0 8px #10B981;
}}

/* Section Headers */
.sec-head {{
    margin: 0.45rem 0 0.95rem 0;
}}
.sec-eyebrow {{
    font-size: 0.71rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.09em;
    color: var(--accent);
    margin-bottom: 0.2rem;
}}
.sec-title {{
    font-size: 1.46rem;
    font-weight: 800;
    color: var(--text-primary);
    letter-spacing: -0.02em;
    margin: 0 0 0.2rem 0;
}}
.sec-desc {{
    font-size: 0.88rem;
    color: var(--text-muted);
    margin: 0;
}}

/* Stat Cards */
.stat-card {{
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 13px;
    padding: 1rem 1.15rem;
    height: 100%;
    position: relative;
    overflow: hidden;
    box-shadow: var(--shadow-sm);
}}
.stat-card::before {{
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 2px;
    background: var(--accent-bar, var(--accent));
}}
.stat-label {{
    font-size: 0.73rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--text-muted);
    margin-bottom: 0.35rem;
}}
.stat-val {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.54rem;
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1.2;
    margin-bottom: 0.26rem;
}}
.stat-sub {{
    font-size: 0.78rem;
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
.waybill-corridor {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: var(--bg-subtle);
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
    font-size: 1.0rem;
    font-weight: 700;
    color: var(--text-primary);
}}
.waybill-specs {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
}}
.spec-box {{
    background: var(--bg-elevated);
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
    justify-content: space-between;
    align-items: center;
}}

/* Risk Driver Cards */
.driver-card {{
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-left: 3px solid #64748B;
    border-radius: 10px;
    padding: 0.68rem 0.9rem;
    margin-bottom: 0.52rem;
}}
.driver-card.danger {{ border-left-color: #F43F5E; }}
.driver-card.warning {{ border-left-color: #F59E0B; }}
.driver-card.safe {{ border-left-color: #10B981; }}
.driver-head {{
    font-size: 0.83rem;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 0.14rem;
}}
.driver-body {{
    font-size: 0.78rem;
    color: var(--text-muted);
    line-height: 1.45;
}}

/* Pipeline Architecture Cards */
.pipe-card {{
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1rem 1.1rem;
    height: 100%;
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
    font-size: 0.95rem;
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
</style>
"""


def _section_header(eyebrow: str, title: str, desc: str) -> None:
    st.markdown(
        f"""
        <div class="sec-head">
            <div class="sec-eyebrow">{eyebrow}</div>
            <div class="sec-title">{title}</div>
            <p class="sec-desc">{desc}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _stat_card(label: str, value: str, sub: str, accent: str = COLOR_PRIMARY) -> str:
    return (
        f'<div class="stat-card" style="--accent-bar: {accent};">'
        f'<div class="stat-label">{label}</div>'
        f'<div class="stat-val">{value}</div>'
        f'<div class="stat-sub">{sub}</div>'
        f"</div>"
    )


def _style_fig(fig: go.Figure, height: int = 350, title: str | None = None) -> go.Figure:
    p = get_active_palette()
    layout_cfg: dict[str, Any] = {
        "template": p["plot_template"],
        "paper_bgcolor": "rgba(0,0,0,0)",
        "plot_bgcolor": p["plot_bg"],
        "height": height,
        "margin": {"l": 18, "r": 18, "t": 44 if title else 20, "b": 20},
        "font": {"family": "Plus Jakarta Sans, sans-serif", "color": p["plot_font"], "size": 12},
    }
    if title:
        layout_cfg["title"] = {"text": title, "font": {"size": 14, "color": p["plot_title"]}}
    fig.update_layout(**layout_cfg)
    fig.update_xaxes(automargin=True)
    fig.update_yaxes(automargin=True)
    return fig
