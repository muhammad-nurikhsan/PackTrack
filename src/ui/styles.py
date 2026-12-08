"""Design system, color palette, monochrome SVGs, and Plotly helpers for PackTrack."""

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
<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#38BDF8"
     stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/>
  <path d="m3.3 7 8.7 5 8.7-5"/>
  <path d="M12 22V12"/>
</svg>
"""

SVG_ARROW = """
<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#64748B"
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
        "role": "Anggota 2 • Preprocessing Pipeline & Feature Engineering",
        "accent": "#38BDF8",
    },
    {
        "initials": "RI",
        "name": "Refi Ikhsanti",
        "nim": "123140126",
        "role": "Anggota 4 • Model Evaluation & Metrics Analysis",
        "accent": "#818CF8",
    },
    {
        "initials": "CS",
        "name": "Choirunnisa Syawaldina",
        "nim": "123140136",
        "role": "Anggota 5 • Web Platform Architecture & ML Integration",
        "accent": "#10B981",
    },
    {
        "initials": "KL",
        "name": "Keira Lakeisha Fachra Fuady",
        "nim": "123140142",
        "role": "Anggota 3 • Model Training & Hyperparameter Tuning",
        "accent": "#F59E0B",
    },
    {
        "initials": "AW",
        "name": "Aryasatya Widyatna Akbar",
        "nim": "123140164",
        "role": "Anggota 1 • Dataset Curation & Exploratory Data Analysis",
        "accent": "#F43F5E",
    },
)

CUSTOM_CSS = """
<style>
/* Hide default Streamlit sidebar, deploy button & footer for clean SaaS top-bar shell */
[data-testid="stSidebar"],
[data-testid="collapsedControl"],
[data-testid="stAppDeployButton"],
[data-testid="stToolbar"] {
    display: none !important;
}
header[data-testid="stHeader"] {
    background: transparent !important;
    height: 0.4rem !important;
}
#MainMenu, footer {
    visibility: hidden;
}

.block-container {
    max-width: 1360px;
    padding-top: 1.05rem;
    padding-bottom: 2.8rem;
}

/* Tactile Hover & Active Feedback for Buttons, Popover Triggers, and Segmented Nav */
div.stButton > button,
div.stDownloadButton > button,
div[data-testid="stPopover"] > div > button {
    transition: all 0.16s cubic-bezier(0.4, 0, 0.2, 1) !important;
    font-weight: 600 !important;
    min-height: 2.5rem !important;
}
div.stButton > button[kind="secondary"],
div.stDownloadButton > button[kind="secondary"],
div[data-testid="stPopover"] > div > button {
    background: #111827 !important;
    border: 1px solid #243044 !important;
    color: #CBD5E1 !important;
}
div.stButton > button[kind="secondary"]:hover,
div.stDownloadButton > button[kind="secondary"]:hover,
div[data-testid="stPopover"] > div > button:hover {
    border-color: rgba(56, 189, 248, 0.65) !important;
    background: rgba(56, 189, 248, 0.10) !important;
    color: #F8FAFC !important;
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(2, 6, 23, 0.35);
}
div.stButton > button[kind="primary"],
div.stDownloadButton > button[kind="primary"] {
    background: linear-gradient(135deg, #38BDF8 0%, #0EA5E9 100%) !important;
    border: 1px solid #7DD3FC !important;
    color: #06101F !important;
    font-weight: 700 !important;
    box-shadow: 0 4px 16px rgba(56, 189, 248, 0.28);
}
div.stButton > button[kind="primary"]:hover,
div.stDownloadButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #7DD3FC 0%, #38BDF8 100%) !important;
    transform: translateY(-1px);
    box-shadow: 0 6px 20px rgba(56, 189, 248, 0.38);
}
div.stButton > button:active,
div.stDownloadButton > button:active,
div[data-testid="stPopover"] > div > button:active {
    transform: translateY(0px) !important;
}

/* Seamless Selectboxes, Inputs & Floating Dropdown / Popover Menus */
div[data-baseweb="select"] > div,
div[data-baseweb="base-input"] {
    background-color: #0D1320 !important;
    border-color: #243044 !important;
    transition: border-color 0.16s ease, box-shadow 0.16s ease, background-color 0.16s ease !important;
}
div[data-baseweb="select"] > div:hover,
div[data-baseweb="base-input"]:hover {
    border-color: rgba(56, 189, 248, 0.45) !important;
}
div[data-baseweb="select"]:focus-within > div,
div[data-baseweb="base-input"]:focus-within {
    border-color: rgba(56, 189, 248, 0.55) !important;
    box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.14) !important;
    outline: none !important;
}
div[data-baseweb="popover"],
div[data-testid="stPopoverBody"] {
    background-color: #0F172A !important;
    border: 1px solid #243044 !important;
    border-radius: 12px !important;
    box-shadow: 0 16px 38px rgba(2, 6, 23, 0.72) !important;
}
div[data-baseweb="menu"],
ul[role="listbox"] {
    background-color: #0F172A !important;
    padding: 5px !important;
    border-radius: 11px !important;
}
li[role="option"] {
    border-radius: 8px !important;
    margin: 2px 3px !important;
    padding: 8px 11px !important;
    transition: background-color 0.12s ease, color 0.12s ease !important;
}
li[role="option"]:hover,
li[role="option"][aria-selected="true"] {
    background-color: rgba(56, 189, 248, 0.14) !important;
    color: #F8FAFC !important;
}

/* Compact Seamless Single-Row File Uploader (Hides '200MB per file • CSV') */
[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] {
    display: flex !important;
    flex-direction: row !important;
    align-items: center !important;
    justify-content: space-between !important;
    gap: 12px !important;
    min-height: 2.55rem !important;
    padding: 0.32rem 0.75rem !important;
    background-color: #0D1320 !important;
    border: 1px dashed rgba(56, 189, 248, 0.36) !important;
    border-radius: 10px !important;
    transition: border-color 0.16s ease, background-color 0.16s ease !important;
}
[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"]:hover {
    border-color: rgba(56, 189, 248, 0.72) !important;
    background-color: rgba(56, 189, 248, 0.05) !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] > div {
    display: none !important;
}
[data-testid="stFileUploaderDropzoneInstructions"]::before {
    content: "Tarik file .csv ke sini atau klik tombol pilih file (10 kolom fitur)";
    font-size: 0.79rem;
    font-weight: 500;
    color: #94A3B8;
}
[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] button {
    min-height: 1.95rem !important;
    padding: 0.2rem 0.75rem !important;
    font-size: 0.78rem !important;
    border-radius: 7px !important;
}

/* Slim Inline Drawer Divider */
.drawer-sep {
    border-top: 1px solid #1F2937;
    margin: 0.55rem 0 0.65rem 0;
}

/* Top SaaS Brand Shell */
.topbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 12px;
    padding: 0.9rem 1.3rem;
    background: rgba(17, 24, 39, 0.86);
    border: 1px solid #1F2937;
    border-radius: 14px;
    margin-bottom: 0.8rem;
}
.brand-left {
    display: flex;
    align-items: center;
    gap: 12px;
}
.brand-icon-box {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 40px;
    height: 40px;
    border-radius: 10px;
    background: rgba(56, 189, 248, 0.10);
    border: 1px solid rgba(56, 189, 248, 0.24);
}
.brand-name {
    font-size: 1.16rem;
    font-weight: 800;
    color: #F8FAFC;
    letter-spacing: -0.02em;
    line-height: 1.15;
}
.brand-tagline {
    font-size: 0.77rem;
    color: #94A3B8;
    font-weight: 500;
}
.topbar-badges {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
}
.sys-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 0.72rem;
    font-weight: 600;
    color: #CBD5E1;
    background: #0B1120;
    border: 1px solid #1F2937;
    padding: 5px 11px;
    border-radius: 999px;
}
.sys-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #10B981;
    box-shadow: 0 0 8px #10B981;
}

/* Section Headers */
.sec-head {
    margin: 0.35rem 0 0.95rem 0;
}
.sec-eyebrow {
    font-size: 0.71rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.09em;
    color: #38BDF8;
    margin-bottom: 0.2rem;
}
.sec-title {
    font-size: 1.46rem;
    font-weight: 800;
    color: #F8FAFC;
    letter-spacing: -0.02em;
    margin: 0 0 0.2rem 0;
}
.sec-desc {
    font-size: 0.88rem;
    color: #94A3B8;
    margin: 0;
}

/* Stat Cards */
.stat-card {
    background: #111827;
    border: 1px solid #1F2937;
    border-radius: 13px;
    padding: 1rem 1.15rem;
    height: 100%;
    position: relative;
    overflow: hidden;
}
.stat-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 2px;
    background: var(--accent, #38BDF8);
}
.stat-label {
    font-size: 0.73rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #94A3B8;
    margin-bottom: 0.35rem;
}
.stat-val {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.54rem;
    font-weight: 700;
    color: #F8FAFC;
    line-height: 1.2;
    margin-bottom: 0.26rem;
}
.stat-sub {
    font-size: 0.78rem;
    color: #64748B;
}

/* Digital Waybill Card */
.waybill {
    background: #111827;
    border: 1px solid #1F2937;
    border-radius: 14px;
    padding: 1.2rem 1.35rem;
    margin-bottom: 0.9rem;
}
.waybill-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-bottom: 0.82rem;
    margin-bottom: 0.9rem;
    border-bottom: 1px solid #1F2937;
}
.waybill-id {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.81rem;
    font-weight: 600;
    color: #94A3B8;
    letter-spacing: 0.05em;
}
.badge-delay {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    padding: 5px 11px;
    border-radius: 999px;
    color: #FDA4AF;
    background: rgba(244, 63, 94, 0.14);
    border: 1px solid rgba(244, 63, 94, 0.4);
}
.badge-safe {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    padding: 5px 11px;
    border-radius: 999px;
    color: #6EE7B7;
    background: rgba(16, 185, 129, 0.14);
    border: 1px solid rgba(16, 185, 129, 0.4);
}
.waybill-corridor {
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: #090D16;
    border: 1px solid #1F2937;
    border-radius: 11px;
    padding: 0.82rem 1.05rem;
    margin-bottom: 0.88rem;
}
.corridor-k {
    font-size: 0.68rem;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: #64748B;
    margin-bottom: 2px;
}
.corridor-v {
    font-size: 1.0rem;
    font-weight: 700;
    color: #F8FAFC;
}
.waybill-specs {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
}
.spec-box {
    background: #0D1320;
    border: 1px solid #1E293B;
    border-radius: 9px;
    padding: 0.55rem 0.7rem;
}
.spec-k {
    font-size: 0.67rem;
    text-transform: uppercase;
    color: #64748B;
    letter-spacing: 0.05em;
}
.spec-v {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.87rem;
    font-weight: 600;
    color: #E2E8F0;
    margin-top: 2px;
}
.sla-banner {
    margin-top: 0.85rem;
    padding: 0.62rem 0.9rem;
    border-radius: 9px;
    background: rgba(56, 189, 248, 0.07);
    border: 1px solid rgba(56, 189, 248, 0.20);
    font-size: 0.81rem;
    color: #CBD5E1;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

/* Risk Driver Cards */
.driver-card {
    background: #111827;
    border: 1px solid #1F2937;
    border-left: 3px solid #64748B;
    border-radius: 10px;
    padding: 0.68rem 0.9rem;
    margin-bottom: 0.52rem;
}
.driver-card.danger { border-left-color: #F43F5E; }
.driver-card.warning { border-left-color: #F59E0B; }
.driver-card.safe { border-left-color: #10B981; }
.driver-head {
    font-size: 0.83rem;
    font-weight: 700;
    color: #F1F5F9;
    margin-bottom: 0.14rem;
}
.driver-body {
    font-size: 0.78rem;
    color: #94A3B8;
    line-height: 1.45;
}

/* Pipeline Architecture Cards */
.pipe-card {
    background: #111827;
    border: 1px solid #1F2937;
    border-radius: 12px;
    padding: 1rem 1.1rem;
    height: 100%;
}
.pipe-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.71rem;
    font-weight: 700;
    color: #38BDF8;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 0.28rem;
}
.pipe-title {
    font-size: 0.95rem;
    font-weight: 700;
    color: #F8FAFC;
    margin-bottom: 0.28rem;
}
.pipe-desc {
    font-size: 0.80rem;
    color: #94A3B8;
    line-height: 1.5;
}

/* Team Profile Cards */
.team-head-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin-bottom: 0.75rem;
}
.team-class-pill {
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    color: #38BDF8;
    background: rgba(56, 189, 248, 0.10);
    border: 1px solid rgba(56, 189, 248, 0.28);
    padding: 4px 11px;
    border-radius: 999px;
}
.team-card {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding: 0.68rem 0.85rem;
    margin-bottom: 0.55rem;
    background: #0D1320;
    border: 1px solid #1E293B;
    border-radius: 11px;
    transition: border-color 0.18s ease, transform 0.18s ease;
}
.team-card:hover {
    border-color: rgba(56, 189, 248, 0.45);
}
.team-left {
    display: flex;
    align-items: center;
    gap: 12px;
    min-width: 0;
}
.team-avatar {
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
    color: var(--m-accent, #38BDF8);
    background: rgba(15, 23, 42, 0.9);
    border: 1px solid var(--m-accent, #38BDF8);
}
.team-name {
    font-size: 0.88rem;
    font-weight: 700;
    color: #F8FAFC;
    line-height: 1.25;
}
.team-role {
    font-size: 0.75rem;
    color: #94A3B8;
    line-height: 1.35;
}
.team-nim {
    flex-shrink: 0;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.74rem;
    font-weight: 600;
    color: #CBD5E1;
    background: #111827;
    border: 1px solid #1F2937;
    padding: 4px 9px;
    border-radius: 7px;
}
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
        f'<div class="stat-card" style="--accent: {accent};">'
        f'<div class="stat-label">{label}</div>'
        f'<div class="stat-val">{value}</div>'
        f'<div class="stat-sub">{sub}</div>'
        f"</div>"
    )


def _style_fig(fig: go.Figure, height: int = 350, title: str | None = None) -> go.Figure:
    layout_cfg: dict[str, Any] = {
        "template": "plotly_dark",
        "paper_bgcolor": "rgba(0,0,0,0)",
        "plot_bgcolor": "rgba(17, 24, 39, 0.55)",
        "height": height,
        "margin": {"l": 18, "r": 18, "t": 44 if title else 20, "b": 20},
        "font": {"family": "Plus Jakarta Sans, sans-serif", "color": "#CBD5E1", "size": 12},
    }
    if title:
        layout_cfg["title"] = {"text": title, "font": {"size": 14, "color": "#F8FAFC"}}
    fig.update_layout(**layout_cfg)
    return fig
