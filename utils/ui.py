"""Shared UI styling, MarketScope branding, components, and reusable question renderers."""

from __future__ import annotations

import io
import re
from pathlib import Path

import pandas as pd
import streamlit as st

from utils.charts import make_graph
from utils.data_loader import load_revenue_data, load_stock_data

MARKETSCOPE_LOGO_SVG = (
    '<svg width="32" height="32" viewBox="0 0 36 36" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="MarketScope Logo">'
    '<rect x="1.5" y="1.5" width="33" height="33" rx="9" fill="#141821" stroke="#9DF55E" stroke-width="1.6"/>'
    '<path d="M9 24.5L15 18.5L20 22L27.5 12" stroke="#9DF55E" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
    '<path d="M22.5 12H27.5V17" stroke="#FACC15" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
    '</svg>'
)

TESLA_BADGE_SVG = (
    '<svg width="38" height="38" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Tesla TSLA">'
    '<rect x="1" y="1" width="38" height="38" rx="10" fill="#0E121A" stroke="#9DF55E" stroke-width="1.4"/>'
    '<path d="M11 13.5C15.5 11.8 24.5 11.8 29 13.5" stroke="#9DF55E" stroke-width="2.3" stroke-linecap="round"/>'
    '<path d="M20 14V28.5" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round"/>'
    '<path d="M14 17.5H26" stroke="#FACC15" stroke-width="1.8" stroke-linecap="round"/>'
    '</svg>'
)

GME_BADGE_SVG = (
    '<svg width="38" height="38" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="GameStop GME">'
    '<rect x="1" y="1" width="38" height="38" rx="10" fill="#0E121A" stroke="#FACC15" stroke-width="1.4"/>'
    '<rect x="10" y="14.5" width="20" height="12" rx="6" stroke="#FACC15" stroke-width="2"/>'
    '<path d="M15.5 18.5V22.5M13.5 20.5H17.5" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round"/>'
    '<circle cx="24.5" cy="19.3" r="1.2" fill="#9DF55E"/>'
    '<circle cx="27" cy="21.7" r="1.2" fill="#9DF55E"/>'
    '</svg>'
)

CUSTOM_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600;700&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap');

    /* Obsidian Dark Theme (#0B0E14 canvas, #141821 cards, #9DF55E lime, #FACC15 gold, #F87171 coral) */
    html, body, .stApp {
        font-family: 'Plus Jakarta Sans', 'Inter', sans-serif;
        background-color: #0B0E14;
        color: #F8FAFC;
    }

    code, pre {
        font-family: 'JetBrains Mono', monospace !important;
    }

    h1, h2, h3, h4 {
        color: #FFFFFF !important;
        letter-spacing: -0.02em;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #0B0E14;
        border-right: 1px solid #1C212C;
    }

    section[data-testid="stSidebar"] div[data-testid="stSidebarUserContent"] {
        padding-top: 0.4rem !important;
    }

    .sb-sec-hdr {
        font-size: 0.66rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        color: #6B7280;
        margin: 0.95rem 0 0.35rem 0.45rem;
    }

    /* Sidebar Navigation Buttons */
    section[data-testid="stSidebar"] div[data-testid="stButton"] > button {
        width: 100%;
        display: flex !important;
        justify-content: flex-start !important;
        align-items: center !important;
        gap: 0.45rem !important;
        text-align: left !important;
        background-color: transparent !important;
        border: 1px solid transparent !important;
        border-radius: 10px !important;
        padding: 0.42rem 0.65rem !important;
        color: #9CA3AF !important;
        font-size: 0.87rem !important;
        font-weight: 600 !important;
        box-shadow: none !important;
        min-height: 2.25rem !important;
    }

    section[data-testid="stSidebar"] div[data-testid="stButton"] > button > div,
    section[data-testid="stSidebar"] div[data-testid="stButton"] > button > span {
        flex: 1 1 auto !important;
        width: 100% !important;
        display: flex !important;
        align-items: center !important;
        justify-content: flex-start !important;
        text-align: left !important;
    }

    section[data-testid="stSidebar"] div[data-testid="stButton"] > button div[data-testid="stMarkdownContainer"] {
        flex: 1 1 auto !important;
        width: 100% !important;
        display: flex !important;
        align-items: center !important;
        justify-content: space-between !important;
        gap: 0.65rem !important;
    }

    section[data-testid="stSidebar"] div[data-testid="stButton"] > button div[data-testid="stMarkdownContainer"] p {
        margin: 0 !important;
        flex: 1 1 auto !important;
    }

    section[data-testid="stSidebar"] div[data-testid="stButton"] > button:hover {
        background-color: #141821 !important;
        border-color: #232936 !important;
        color: #FFFFFF !important;
    }

    section[data-testid="stSidebar"] div[data-testid="stButton"] > button[kind="primary"] {
        background-color: rgba(157, 245, 94, 0.12) !important;
        border: 1px solid rgba(157, 245, 94, 0.42) !important;
        color: #9DF55E !important;
        font-weight: 700 !important;
    }

    section[data-testid="stSidebar"] div[data-testid="stButton"] > button[kind="primary"]:hover {
        background-color: rgba(157, 245, 94, 0.18) !important;
        border-color: rgba(157, 245, 94, 0.6) !important;
    }

    .st-key-sb_tsla_stock,
    .st-key-sb_tsla_rev,
    .st-key-sb_gme_stock,
    .st-key-sb_gme_rev {
        margin-left: 0.75rem;
        padding-left: 0.55rem;
        border-left: 1px solid #232936;
    }

    .sb-pill-tsla {
        display: inline-flex;
        align-items: center;
        gap: 0.3rem;
        background: rgba(74, 222, 128, 0.12);
        border: 1px solid rgba(74, 222, 128, 0.28);
        color: #4ADE80;
        border-radius: 999px;
        padding: 0.12rem 0.5rem;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.68rem;
        font-weight: 700;
        white-space: nowrap;
    }

    .sb-pill-gme {
        display: inline-flex;
        align-items: center;
        gap: 0.3rem;
        background: rgba(248, 113, 113, 0.12);
        border: 1px solid rgba(248, 113, 113, 0.28);
        color: #F87171;
        border-radius: 999px;
        padding: 0.12rem 0.5rem;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.68rem;
        font-weight: 700;
        white-space: nowrap;
    }

    .sb-pct {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.73rem;
        font-weight: 700;
        color: #4ADE80;
        white-space: nowrap;
    }

    .sb-pct.neg {
        color: #F87171;
    }

    .sb-footer-card {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background-color: #12161F;
        border: 1px solid #232936;
        border-radius: 12px;
        padding: 0.65rem 0.8rem;
        margin-top: 1.1rem;
    }

    .sb-live-dot {
        display: inline-block;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background-color: #10B981;
        margin-right: 0.45rem;
    }

    .sb-v-badge {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.68rem;
        font-weight: 700;
        color: #9DF55E;
        background: rgba(157, 245, 94, 0.1);
        border: 1px solid rgba(157, 245, 94, 0.35);
        border-radius: 6px;
        padding: 0.14rem 0.42rem;
    }

    /* Bento Cards */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #141821;
        border: 1px solid #232936 !important;
        border-radius: 16px !important;
        padding: 0.2rem !important;
        transition: border-color 0.2s ease;
    }

    div[data-testid="stVerticalBlockBorderWrapper"]:hover {
        border-color: #343D4F !important;
    }

    /* Top Header Brand */
    .fx-brand {
        display: flex;
        align-items: center;
        gap: 0.65rem;
    }

    .fx-brand-name {
        font-size: 1.18rem;
        font-weight: 800;
        color: #FFFFFF;
        letter-spacing: -0.02em;
    }

    .fx-brand-name span {
        color: #9DF55E;
    }

    /* OHLC Strip inside Main Card */
    .fx-ohlc-bar {
        display: flex;
        flex-wrap: wrap;
        justify-content: space-between;
        align-items: center;
        gap: 0.75rem;
        background-color: #181D27;
        border: 1px solid #232936;
        border-radius: 12px;
        padding: 0.65rem 1rem;
        margin-bottom: 0.85rem;
    }

    .fx-ohlc-metrics {
        display: flex;
        flex-wrap: wrap;
        gap: 1rem;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.78rem;
        color: #8B94A6;
    }

    .fx-ohlc-metrics span strong {
        color: #F87171;
        font-weight: 600;
    }

    .fx-ohlc-metrics span.pos strong {
        color: #4ADE80;
    }

    /* Price Headline */
    .fx-price-hero {
        display: flex;
        align-items: baseline;
        gap: 0.75rem;
        margin-bottom: 0.25rem;
    }

    .fx-price-val {
        font-family: 'JetBrains Mono', monospace;
        font-size: 2.15rem;
        font-weight: 800;
        color: #FFFFFF;
        line-height: 1.1;
    }

    .fx-delta-pill {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.78rem;
        font-weight: 700;
        padding: 0.2rem 0.6rem;
        border-radius: 999px;
        background: rgba(74, 222, 128, 0.14);
        color: #4ADE80;
        border: 1px solid rgba(74, 222, 128, 0.3);
    }

    .fx-delta-pill.neg {
        background: rgba(248, 113, 113, 0.14);
        color: #F87171;
        border-color: rgba(248, 113, 113, 0.3);
    }

    /* Highlight Lime Card & Gold Card (Inspired by Debit Card widget) */
    .fx-lime-card {
        background: linear-gradient(135deg, #A3F663 0%, #86EF4A 100%);
        border-radius: 14px;
        padding: 1rem 1.15rem;
        color: #0B0E14;
        margin: 0.4rem 0 0.65rem 0;
        box-shadow: 0 8px 20px rgba(157, 245, 94, 0.18);
    }

    .fx-lime-label {
        font-size: 0.72rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #1A2E05;
        margin-bottom: 0.35rem;
    }

    .fx-lime-value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.55rem;
        font-weight: 800;
        color: #0B0E14;
        line-height: 1.15;
    }

    .fx-lime-sub {
        font-size: 0.74rem;
        font-weight: 600;
        color: #274409;
        margin-top: 0.25rem;
    }

    .fx-gold-card {
        background: linear-gradient(135deg, #FACC15 0%, #EAB308 100%);
        border-radius: 14px;
        padding: 1rem 1.05rem;
        color: #0B0E14;
        margin: 0.4rem 0 0.65rem 0;
    }

    .fx-balance-big {
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.9rem;
        font-weight: 800;
        color: #FFFFFF;
        line-height: 1.15;
        margin: 0.15rem 0;
    }

    /* Section Headings */
    .ms-section-head {
        margin: 1.5rem 0 0.8rem 0;
        padding-bottom: 0.4rem;
        border-bottom: 1px solid #232936;
    }

    .ms-section-title {
        font-size: 1.2rem;
        font-weight: 700;
        color: #FFFFFF;
        margin: 0;
    }

    .ms-section-sub {
        font-size: 0.84rem;
        color: #8B94A6;
        margin: 0.18rem 0 0 0;
    }

    /* Metric Cards */
    .metric-card {
        background-color: #141821;
        border: 1px solid #232936;
        border-radius: 14px;
        padding: 0.95rem 1.1rem;
        margin-bottom: 0.65rem;
    }

    .metric-label {
        font-size: 0.72rem;
        font-weight: 600;
        color: #8B94A6;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        margin-bottom: 0.25rem;
    }

    .metric-value {
        font-family: 'JetBrains Mono', monospace;
        font-variant-numeric: tabular-nums;
        font-size: 1.45rem;
        font-weight: 700;
        color: #FFFFFF;
    }

    .metric-sub {
        font-size: 0.78rem;
        color: #9DF55E;
        margin-top: 0.22rem;
    }

    /* Pill Tags */
    .ms-pill {
        display: inline-block;
        font-size: 0.72rem;
        font-weight: 600;
        padding: 0.14rem 0.58rem;
        border-radius: 999px;
        background: #1C222E;
        border: 1px solid #2B3344;
        color: #CBD5E1;
    }

    .ms-pill.lime {
        background: rgba(157, 245, 94, 0.14);
        border-color: rgba(157, 245, 94, 0.4);
        color: #9DF55E;
    }

    .ms-pill.gold {
        background: rgba(250, 204, 21, 0.14);
        border-color: rgba(250, 204, 21, 0.4);
        color: #FACC15;
    }

    /* Company & Tech Cards */
    .company-header {
        display: flex;
        align-items: center;
        gap: 0.8rem;
        margin-bottom: 0.5rem;
    }

    .company-title {
        font-size: 1.1rem;
        font-weight: 700;
        color: #FFFFFF;
    }

    .company-meta {
        font-size: 0.8rem;
        color: #8B94A6;
    }

    .tech-card {
        background-color: #141821;
        border: 1px solid #232936;
        border-radius: 12px;
        padding: 0.8rem 0.95rem;
        margin-bottom: 0.6rem;
    }

    .tech-name {
        font-weight: 700;
        font-size: 0.92rem;
        color: #FFFFFF;
    }

    .tech-role {
        font-size: 0.76rem;
        color: #8B94A6;
    }

    /* 6-Step Workflow */
    .ms-workflow-wrap {
        display: grid;
        grid-template-columns: repeat(6, 1fr);
        gap: 0.6rem;
        margin: 0.7rem 0 1.2rem 0;
    }

    .ms-step-box {
        background-color: #141821;
        border: 1px solid #232936;
        border-top: 3px solid #9DF55E;
        border-radius: 12px;
        padding: 0.8rem 0.65rem;
        text-align: center;
    }

    .ms-step-num {
        display: inline-block;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.7rem;
        font-weight: 700;
        color: #0B0E14;
        background: #9DF55E;
        border-radius: 999px;
        padding: 0.1rem 0.5rem;
        margin-bottom: 0.35rem;
    }

    .ms-step-title {
        font-size: 0.8rem;
        font-weight: 600;
        color: #FFFFFF;
        line-height: 1.3;
    }

    /* Question Banner (Subpages) */
    .question-box {
        background-color: #141821;
        border: 1px solid #232936;
        border-left: 4px solid #9DF55E;
        border-radius: 14px;
        padding: 1.15rem 1.4rem;
        margin-bottom: 1.15rem;
    }

    .question-badge {
        display: inline-block;
        background: rgba(157, 245, 94, 0.14);
        color: #9DF55E;
        border: 1px solid rgba(157, 245, 94, 0.35);
        border-radius: 999px;
        padding: 0.15rem 0.7rem;
        font-size: 0.75rem;
        font-weight: 700;
        margin-bottom: 0.45rem;
    }

    .source-banner {
        background-color: #141821;
        border: 1px solid #232936;
        border-radius: 12px;
        padding: 0.85rem 1.1rem;
        margin: 0.75rem 0 1.15rem 0;
        font-size: 0.87rem;
        line-height: 1.55;
        color: #CBD5E1;
    }

    /* Buttons */
    div[data-testid="stDownloadButton"] > button,
    div[data-testid="stButton"] > button {
        border-radius: 10px;
        border: 1px solid #2A3242;
        background-color: #191F2C;
        color: #F8FAFC;
        font-weight: 600;
        font-size: 0.84rem;
        transition: background-color 0.16s ease, border-color 0.16s ease, color 0.16s ease;
    }

    div[data-testid="stDownloadButton"] > button:hover,
    div[data-testid="stButton"] > button:hover {
        border-color: #9DF55E;
        background-color: #202838;
        color: #FFFFFF;
    }

    div[data-testid="stButton"] > button[kind="primary"] {
        background-color: #9DF55E !important;
        border-color: #9DF55E !important;
        color: #0B0E14 !important;
        font-weight: 700 !important;
    }

    div[data-testid="stButton"] > button[kind="primary"]:hover {
        background-color: #86EF4A !important;
        border-color: #86EF4A !important;
    }

    .js-plotly-plot {
        border-radius: 12px;
        overflow: hidden;
    }

    /* Footer */
    .ms-footer {
        background-color: #141821;
        border: 1px solid #232936;
        border-radius: 16px;
        padding: 1.35rem 1.5rem;
        margin-top: 1.75rem;
    }

    @media (max-width: 992px) {
        .ms-workflow-wrap {
            grid-template-columns: repeat(2, 1fr);
        }
    }

    @media (max-width: 640px) {
        .fx-price-val {
            font-size: 1.65rem;
        }
        .ms-workflow-wrap {
            grid-template-columns: 1fr;
        }
    }
</style>
"""


def apply_custom_css() -> None:
    """Inject MarketScope obsidian-emerald fintech CSS."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def _latest_daily_pct(csv_path: Path) -> str:
    """Compute formatted latest daily % change directly from verified stock CSV."""
    try:
        if not csv_path.exists():
            return ""
        df = pd.read_csv(csv_path, usecols=["Close"]).dropna()
        if len(df) < 2:
            return ""
        prev_c = float(df["Close"].iloc[-2])
        curr_c = float(df["Close"].iloc[-1])
        if prev_c == 0:
            return ""
        pct = ((curr_c - prev_c) / prev_c) * 100.0
        sign = "+" if pct >= 0 else ""
        return f"{sign}{pct:.2f}%"
    except Exception:
        return ""


def _toggle_sidebar_group(key: str) -> None:
    """Toggle collapsible equity group in session state cleanly before render."""
    st.session_state[key] = not st.session_state.get(key, False)


def render_sidebar_brand(active_title: str = "Overview", page_map: dict | None = None) -> None:
    """Render the custom expandable MarketScope sidebar matching the fintech reference."""
    root = Path(__file__).resolve().parent.parent
    logo_file = root / "assets" / "marketscope_logo.svg"
    if logo_file.exists():
        st.logo(str(logo_file), size="large")

    def _nav_to(title: str, fallback_path: str) -> None:
        if page_map and title in page_map:
            st.switch_page(page_map[title])
        else:
            st.switch_page(fallback_path)

    # Auto-expand whichever equity group contains the active page
    if "sb_tesla_open" not in st.session_state:
        st.session_state.sb_tesla_open = True
    if "sb_gme_open" not in st.session_state:
        st.session_state.sb_gme_open = False
    if active_title in ("Tesla Stock", "Tesla Revenue"):
        st.session_state.sb_tesla_open = True
    elif active_title in ("GameStop Stock", "GameStop Revenue"):
        st.session_state.sb_gme_open = True

    tsla_pct = _latest_daily_pct(root / "data" / "tesla_stock.csv")
    gme_pct = _latest_daily_pct(root / "data" / "gme_stock.csv")
    tsla_pct_color = "#F87171" if tsla_pct.startswith("-") else "#4ADE80"
    gme_pct_color = "#F87171" if gme_pct.startswith("-") else "#4ADE80"
    tsla_chev = "⌄" if st.session_state.sb_tesla_open else "›"
    gme_chev = "⌄" if st.session_state.sb_gme_open else "›"

    # Inject unified clickable badges & chevrons inside each single full-width button
    st.markdown(
        f"""
        <style>
        .st-key-sb_grp_tesla button div[data-testid="stMarkdownContainer"]::after {{
            content: "• TSLA";
            margin-left: auto;
            background: rgba(74, 222, 128, 0.12);
            border: 1px solid rgba(74, 222, 128, 0.28);
            color: #4ADE80;
            border-radius: 999px;
            padding: 0.1rem 0.5rem;
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.68rem;
            font-weight: 700;
        }}
        .st-key-sb_grp_tesla button::after {{
            content: "{tsla_chev}";
            color: #6B7280;
            font-size: 0.95rem;
            margin-left: 0.35rem;
        }}
        .st-key-sb_grp_gme button div[data-testid="stMarkdownContainer"]::after {{
            content: "• GME";
            margin-left: auto;
            background: rgba(248, 113, 113, 0.12);
            border: 1px solid rgba(248, 113, 113, 0.28);
            color: #F87171;
            border-radius: 999px;
            padding: 0.1rem 0.5rem;
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.68rem;
            font-weight: 700;
        }}
        .st-key-sb_grp_gme button::after {{
            content: "{gme_chev}";
            color: #6B7280;
            font-size: 0.95rem;
            margin-left: 0.35rem;
        }}
        .st-key-sb_tsla_stock button div[data-testid="stMarkdownContainer"]::after {{
            content: "{tsla_pct}";
            margin-left: auto;
            color: {tsla_pct_color};
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.72rem;
            font-weight: 700;
        }}
        .st-key-sb_gme_stock button div[data-testid="stMarkdownContainer"]::after {{
            content: "{gme_pct}";
            margin-left: auto;
            color: {gme_pct_color};
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.72rem;
            font-weight: 700;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )

    with st.sidebar:
        st.markdown('<div class="sb-sec-hdr">PLATFORM</div>', unsafe_allow_html=True)
        if st.button(
            "Overview",
            icon=":material/grid_view:",
            key="sb_overview",
            type="primary" if active_title == "Overview" else "secondary",
            width="stretch",
        ):
            _nav_to("Overview", "app.py")

        st.markdown('<div class="sb-sec-hdr">EQUITIES</div>', unsafe_allow_html=True)

        st.button(
            "Tesla",
            icon=":material/bolt:",
            key="sb_grp_tesla",
            on_click=_toggle_sidebar_group,
            args=("sb_tesla_open",),
            width="stretch",
        )

        if st.session_state.sb_tesla_open:
            if st.button(
                "Tesla Stock",
                icon=":material/show_chart:",
                key="sb_tsla_stock",
                type="primary" if active_title == "Tesla Stock" else "secondary",
                width="stretch",
            ):
                _nav_to("Tesla Stock", "pages/q1_tesla_stock.py")

            if st.button(
                "Tesla Revenue",
                icon=":material/attach_money:",
                key="sb_tsla_rev",
                type="primary" if active_title == "Tesla Revenue" else "secondary",
                width="stretch",
            ):
                _nav_to("Tesla Revenue", "pages/q2_tesla_revenue.py")

        st.button(
            "GameStop",
            icon=":material/sports_esports:",
            key="sb_grp_gme",
            on_click=_toggle_sidebar_group,
            args=("sb_gme_open",),
            width="stretch",
        )

        if st.session_state.sb_gme_open:
            if st.button(
                "GameStop Stock",
                icon=":material/show_chart:",
                key="sb_gme_stock",
                type="primary" if active_title == "GameStop Stock" else "secondary",
                width="stretch",
            ):
                _nav_to("GameStop Stock", "pages/q3_gme_stock.py")

            if st.button(
                "GameStop Revenue",
                icon=":material/attach_money:",
                key="sb_gme_rev",
                type="primary" if active_title == "GameStop Revenue" else "secondary",
                width="stretch",
            ):
                _nav_to("GameStop Revenue", "pages/q4_gme_revenue.py")

        st.markdown('<div class="sb-sec-hdr">DASHBOARDS</div>', unsafe_allow_html=True)
        if st.button(
            "Tesla Dashboard",
            icon=":material/bar_chart:",
            key="sb_tsla_dash",
            type="primary" if active_title == "Tesla Dashboard" else "secondary",
            width="stretch",
        ):
            _nav_to("Tesla Dashboard", "pages/q5_tesla_dashboard.py")
        if st.button(
            "GameStop Dashboard",
            icon=":material/pie_chart:",
            key="sb_gme_dash",
            type="primary" if active_title == "GameStop Dashboard" else "secondary",
            width="stretch",
        ):
            _nav_to("GameStop Dashboard", "pages/q6_gme_dashboard.py")

        st.markdown('<div class="sb-sec-hdr">WORKSPACE</div>', unsafe_allow_html=True)
        if st.button(
            "Notebook Sharing",
            icon=":material/menu_book:",
            key="sb_notebook",
            type="primary" if active_title == "Notebook Sharing" else "secondary",
            width="stretch",
        ):
            _nav_to("Notebook Sharing", "pages/q7_notebook_sharing.py")
        if st.button(
            "Data Explorer",
            icon=":material/table_chart:",
            key="sb_explorer",
            type="primary" if active_title == "Data Explorer" else "secondary",
            width="stretch",
        ):
            _nav_to("Data Explorer", "pages/data_explorer.py")
        if st.button(
            "Project Overview",
            icon=":material/info:",
            key="sb_overview_page",
            type="primary" if active_title == "Project Overview" else "secondary",
            width="stretch",
        ):
            _nav_to("Project Overview", "pages/about.py")

        st.markdown(
            '<div class="sb-footer-card">'
            '<div style="display:flex;align-items:center;">'
            '<span class="sb-live-dot"></span>'
            '<div><div style="font-size:0.8rem;font-weight:700;color:#FFFFFF;line-height:1.15;">Market Live</div>'
            '<div style="font-size:0.7rem;color:#6B7280;">NYSE &amp; NASDAQ</div></div>'
            '</div>'
            '<span class="sb-v-badge">v2.4</span>'
            '</div>',
            unsafe_allow_html=True,
        )


def render_section_heading(title: str, subtitle: str = "") -> None:
    """Render a clean section heading and optional subtitle."""
    formatted = re.sub(r"`([^`]+)`", r"<code>\1</code>", title)
    sub_html = f'<p class="ms-section-sub">{subtitle}</p>' if subtitle else ""
    st.markdown(
        f'<div class="ms-section-head"><h2 class="ms-section-title">{formatted}</h2>{sub_html}</div>',
        unsafe_allow_html=True,
    )


def render_question_banner(q_label: str, marks: int, title: str, prompt_text: str) -> None:
    """Display the official Coursera question badge, title, and prompt."""
    st.markdown(
        f'<div class="question-box">'
        f'<div class="question-badge">{q_label} • {marks} {"Mark" if marks == 1 else "Marks"}</div>'
        f'<h2 style="margin:0.2rem 0 0.45rem 0;">{title}</h2>'
        f'<p style="margin:0;color:#CBD5E1;line-height:1.55;">{prompt_text}</p>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_metric_card(label: str, value: str, subtext: str = "") -> None:
    """Render a styled financial or project metric card."""
    sub_html = f'<div class="metric-sub">{subtext}</div>' if subtext else ""
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">{label}</div>'
        f'<div class="metric-value">{value}</div>{sub_html}</div>',
        unsafe_allow_html=True,
    )


def render_source_metadata(meta: dict) -> None:
    """Display data source, retrieval timestamp, and any fallback notice."""
    mode = "Verified CSV Cache" if meta.get("is_cached") else "Live Extraction"
    note_html = f"<br><strong>Note:</strong> {meta['source_note']}" if meta.get("source_note") else ""
    fallback_html = (
        f"<br><span style='color:#FACC15;'><strong>Notice:</strong> {meta['fallback_notice']}</span>"
        if meta.get("fallback_notice")
        else ""
    )
    st.markdown(
        f'<div class="source-banner">'
        f'<strong>Data Source:</strong> {meta.get("source", "N/A")}<br>'
        f'<strong>Retrieval Mode:</strong> {mode} &nbsp;|&nbsp; '
        f'<strong>Retrieved At:</strong> {meta.get("retrieved_at", "Unknown")}'
        f'{note_html}{fallback_html}</div>',
        unsafe_allow_html=True,
    )


def dataframe_to_csv_bytes(df: pd.DataFrame) -> bytes:
    """Serialize DataFrame to UTF-8 CSV bytes for Streamlit download button."""
    buf = io.StringIO()
    df.to_csv(buf, index=False)
    return buf.getvalue().encode("utf-8")


def render_stock_question_page(
    *,
    q_label: str,
    marks: int,
    title: str,
    prompt_text: str,
    explanation: str,
    ticker: str,
    company_name: str,
    dataset_key: str,
    var_name: str,
    code_snippet: str,
) -> None:
    """Shared renderer for Q1 (Tesla Stock) and Q3 (GameStop Stock)."""
    render_question_banner(q_label, marks, title, prompt_text)

    col_btn, col_info = st.columns([1, 3])
    with col_btn:
        force_refresh = st.button(f"Refresh Live {ticker} Data", key=f"refresh_{dataset_key}")
    with col_info:
        st.caption("Uses live `yfinance` extraction when refreshed or verified CSV cache from `data/`.")

    try:
        with st.spinner(f"Loading {company_name} ({ticker}) historical market data..."):
            df, meta = load_stock_data(ticker, company_name, dataset_key, force_refresh=force_refresh)
        if force_refresh and not meta.get("is_cached"):
            st.toast(f"Refreshed live {ticker} stock data ({meta['rows']:,} rows).")
    except Exception as exc:
        st.error(f"Could not extract {company_name} stock data: {exc}")
        return

    render_source_metadata(meta)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_metric_card("Dataset Shape", f"{meta['rows']:,} × {meta['columns']}", f"Variable: {var_name}")
    with c2:
        render_metric_card("Date Range", f"{meta['start_date']}", f"to {meta['end_date']}")
    with c3:
        latest_close = pd.to_numeric(df["Close"], errors="coerce").dropna().iloc[-1]
        render_metric_card("Latest Close", f"${latest_close:,.2f}", f"Ticker: {ticker}")
    with c4:
        render_metric_card("Data Quality", f"{meta['duplicate_dates']} Dups", f"{meta['missing_close']} Missing Close")

    render_section_heading("Explanation")
    st.markdown(explanation)

    render_section_heading("Complete Python Solution")
    st.code(code_snippet, language="python")

    render_section_heading(f"Actual Execution Output (`{var_name}.head()`)")
    st.write(f"**Column Names:** `{meta['column_names']}`")
    st.dataframe(df.head(5), width="stretch")

    with st.expander(f"View Full {company_name} Stock Dataset ({len(df):,} rows)"):
        st.dataframe(df, width="stretch", height=360)

    csv_name = Path(meta["csv_path"]).name
    st.download_button(
        label=f"Download {csv_name}",
        data=dataframe_to_csv_bytes(df),
        file_name=csv_name,
        mime="text/csv",
    )


def render_revenue_question_page(
    *,
    q_label: str,
    marks: int,
    title: str,
    prompt_text: str,
    explanation: str,
    url: str,
    table_keyword: str,
    company_name: str,
    dataset_key: str,
    var_name: str,
    code_snippet: str,
) -> None:
    """Shared renderer for Q2 (Tesla Revenue) and Q4 (GameStop Revenue)."""
    render_question_banner(q_label, marks, title, prompt_text)

    col_btn, col_info = st.columns([1, 3])
    with col_btn:
        force_refresh = st.button(f"Re-scrape {company_name} Revenue", key=f"refresh_{dataset_key}")
    with col_info:
        st.caption("Scrapes HTML table with `requests` + `BeautifulSoup` and cleans `$`, `,`, and invalid rows.")

    try:
        with st.spinner(f"Scraping and cleaning {company_name} quarterly revenue..."):
            df, meta = load_revenue_data(url, table_keyword, company_name, dataset_key, force_refresh=force_refresh)
        if force_refresh and not meta.get("is_cached"):
            st.toast(f"Re-scraped {company_name} revenue ({meta['rows']} quarters).")
    except Exception as exc:
        st.error(f"Could not scrape {company_name} revenue data: {exc}")
        return

    render_source_metadata(meta)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_metric_card("Cleaned Rows", f"{meta['rows']}", f"Dropped {meta['dropped_rows']} invalid/empty")
    with c2:
        render_metric_card("Date Range", f"{meta['start_date']}", f"to {meta['end_date']}")
    with c3:
        max_rev = pd.to_numeric(df["Revenue"], errors="coerce").max()
        render_metric_card("Peak Quarterly Rev", f"${max_rev:,.0f}M", meta["unit"])
    with c4:
        render_metric_card("Numeric Dtype", meta["revenue_dtype"], "Cleaned of $ and commas")

    render_section_heading("Explanation")
    st.markdown(explanation)

    render_section_heading("Complete Python Solution")
    st.code(code_snippet, language="python")

    render_section_heading(f"Actual Execution Output (`{var_name}.tail()`)")
    st.dataframe(df.tail(5), width="stretch")

    render_section_heading(f"Complete Cleaned Dataset (`{var_name}`)")
    st.dataframe(df, width="stretch", height=360)

    csv_name = Path(meta["csv_path"]).name
    st.download_button(
        label=f"Download {csv_name}",
        data=dataframe_to_csv_bytes(df),
        file_name=csv_name,
        mime="text/csv",
    )


def render_dashboard_question_page(
    *,
    q_label: str,
    marks: int,
    title: str,
    prompt_text: str,
    explanation: str,
    ticker: str,
    company_name: str,
    stock_key: str,
    rev_url: str,
    table_keyword: str,
    rev_key: str,
    code_snippet: str,
) -> None:
    """Shared renderer for Q5 (Tesla Dashboard) and Q6 (GameStop Dashboard)."""
    render_question_banner(q_label, marks, title, prompt_text)

    try:
        with st.spinner(f"Building interactive {company_name} dashboard..."):
            stock_df, stock_meta = load_stock_data(ticker, company_name, stock_key)
            rev_df, rev_meta = load_revenue_data(rev_url, table_keyword, company_name, rev_key)
    except Exception as exc:
        st.error(f"Could not load datasets for {company_name} dashboard: {exc}")
        return

    c1, c2 = st.columns(2)
    with c1:
        render_source_metadata(stock_meta)
    with c2:
        render_source_metadata(rev_meta)

    render_section_heading("Interactive Dashboard Output")
    fig = make_graph(stock_df, rev_df, company_name)
    st.plotly_chart(fig, width="stretch")

    render_section_heading("Explanation")
    st.markdown(explanation)

    render_section_heading("Complete Python Solution (`make_graph`)")
    st.code(code_snippet, language="python")
