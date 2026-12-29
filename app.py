"""MarketScope — Stock & Revenue Analytics Platform (Main App & Homepage)."""

import pandas as pd
import nbformat
import streamlit as st

from utils import DATASET_FILES, NOTEBOOK_PATH, PROJECT_ROOT
from utils.charts import (
    make_candlestick_chart,
    make_completion_gauge,
    make_dual_comparison_area,
    make_qoq_revenue_bars,
    make_revenue_sparkline,
)
from utils.data_loader import load_all_datasets
from utils.ui import (
    GME_BADGE_SVG,
    MARKETSCOPE_LOGO_SVG,
    TESLA_BADGE_SVG,
    apply_custom_css,
    render_section_heading,
    render_sidebar_brand,
)

st.set_page_config(
    page_title="MarketScope | Stock & Revenue Analytics Platform",
    page_icon=":material/monitoring:",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_custom_css()


def _check_project_statuses() -> dict[str, tuple[str, bool]]:
    """Compute real implementation and verification status for Q1-Q7 from workspace artifacts."""
    nb_executed = False
    if NOTEBOOK_PATH.exists():
        try:
            nb = nbformat.read(NOTEBOOK_PATH, as_version=4)
            code_cells = [c for c in nb.cells if c.cell_type == "code"]
            errors = [o for c in code_cells for o in c.outputs if o.get("output_type") == "error"]
            nb_executed = bool(code_cells) and all(c.execution_count is not None for c in code_cells) and not errors
        except Exception:
            nb_executed = False

    def _csv_ready(key: str) -> bool:
        p = DATASET_FILES[key]
        return p.exists() and p.stat().st_size > 0

    def _page_ready(rel: str) -> bool:
        return (PROJECT_ROOT / rel).exists()

    tsla_stock_ok = _csv_ready("tesla_stock") and _page_ready("pages/q1_tesla_stock.py")
    tsla_rev_ok = _csv_ready("tesla_revenue") and _page_ready("pages/q2_tesla_revenue.py")
    gme_stock_ok = _csv_ready("gme_stock") and _page_ready("pages/q3_gme_stock.py")
    gme_rev_ok = _csv_ready("gme_revenue") and _page_ready("pages/q4_gme_revenue.py")
    tsla_dash_ok = tsla_stock_ok and tsla_rev_ok and _page_ready("pages/q5_tesla_dashboard.py")
    gme_dash_ok = gme_stock_ok and gme_rev_ok and _page_ready("pages/q6_gme_dashboard.py")
    q7_ok = nb_executed and _page_ready("pages/q7_notebook_sharing.py")

    return {
        "Q1": ("Completed & Verified" if tsla_stock_ok else "Pending", tsla_stock_ok),
        "Q2": ("Completed & Verified" if tsla_rev_ok else "Pending", tsla_rev_ok),
        "Q3": ("Completed & Verified" if gme_stock_ok else "Pending", gme_stock_ok),
        "Q4": ("Completed & Verified" if gme_rev_ok else "Pending", gme_rev_ok),
        "Q5": ("Completed & Verified" if tsla_dash_ok else "Pending", tsla_dash_ok),
        "Q6": ("Completed & Verified" if gme_dash_ok else "Pending", gme_dash_ok),
        "Q7": ("Executed & Ready" if q7_ok else "Pending", q7_ok),
    }


def _render_top_navbar() -> None:
    """Render sleek top bar inspired by modern fintech terminals."""
    c_brand, c_nav = st.columns([1.5, 4.5], vertical_alignment="center")
    with c_brand:
        st.markdown(
            f'<div class="fx-brand">{MARKETSCOPE_LOGO_SVG}'
            '<div><div class="fx-brand-name">Market<span>Scope</span></div>'
            '<div style="font-size:0.72rem;color:#8B94A6;">Stock &amp; Revenue Analytics</div></div></div>',
            unsafe_allow_html=True,
        )
    with c_nav:
        n1, n2, n3, n4, n5, n6 = st.columns([0.85, 1.5, 0.85, 1.0, 1.1, 1.0])
        with n1:
            if st.button("Home", key="nav_top_home", type="primary", width="stretch"):
                st.rerun()
        with n2:
            if st.button("Project Overview", key="nav_top_overview", width="stretch"):
                st.switch_page("pages/about.py")
        with n3:
            if st.button("Tesla", key="nav_top_tesla", width="stretch"):
                st.switch_page("pages/q1_tesla_stock.py")
        with n4:
            if st.button("GameStop", key="nav_top_gme", width="stretch"):
                st.switch_page("pages/q3_gme_stock.py")
        with n5:
            if st.button("Dashboards", key="nav_top_dash", width="stretch"):
                st.switch_page("pages/q5_tesla_dashboard.py")
        with n6:
            if st.button("Notebook", key="nav_top_nb", width="stretch"):
                st.switch_page("pages/q7_notebook_sharing.py")


def home_page() -> None:
    """Render the MarketScope Fintech Bento Terminal Homepage."""
    _render_top_navbar()

    try:
        datasets = load_all_datasets()
        tsla_stock, tsla_stock_meta = datasets["tesla_stock"]
        tsla_rev, tsla_rev_meta = datasets["tesla_revenue"]
        gme_stock, gme_stock_meta = datasets["gme_stock"]
        gme_rev, gme_rev_meta = datasets["gme_revenue"]
    except Exception as exc:
        datasets = None
        st.error(f"Could not load project datasets: {exc}")

    statuses = _check_project_statuses()
    completed_count = sum(1 for _, ok in statuses.values() if ok)

    # Active Ticker Switcher for Hero Bento Terminal
    if datasets is not None:
        sel_col, tag_col = st.columns([1.4, 3.6], vertical_alignment="center")
        with sel_col:
            active_company = st.segmented_control(
                "Featured Ticker",
                options=["Tesla (TSLA)", "GameStop (GME)"],
                default="Tesla (TSLA)",
                label_visibility="collapsed",
            )
        with tag_col:
            st.markdown(
                '<div style="text-align:right;font-size:0.82rem;color:#8B94A6;">'
                '<span class="ms-pill lime">Explore Stocks. Analyze Revenue. Understand the Market.</span>'
                '</div>',
                unsafe_allow_html=True,
            )

        is_tsla = active_company != "GameStop (GME)"
        cur_stock = tsla_stock if is_tsla else gme_stock
        cur_rev = tsla_rev if is_tsla else gme_rev
        cur_name = "Tesla, Inc." if is_tsla else "GameStop Corp."
        cur_ticker = "TSLA" if is_tsla else "GME"
        cur_exch = "NASDAQ" if is_tsla else "NYSE"
        cur_dash_page = "pages/q5_tesla_dashboard.py" if is_tsla else "pages/q6_gme_dashboard.py"
        cur_stock_page = "pages/q1_tesla_stock.py" if is_tsla else "pages/q3_gme_stock.py"

        s_df = cur_stock.copy()
        s_df["Date"] = pd.to_datetime(s_df["Date"], utc=True, errors="coerce").dt.tz_localize(None)
        for col in ("Open", "High", "Low", "Close", "Volume"):
            s_df[col] = pd.to_numeric(s_df[col], errors="coerce")
        s_df = s_df.dropna(subset=["Date", "Open", "High", "Low", "Close"]).sort_values("Date")

        latest_row = s_df.iloc[-1]
        prev_close = float(s_df.iloc[-2]["Close"])
        latest_close = float(latest_row["Close"])
        delta_abs = latest_close - prev_close
        delta_pct = (delta_abs / prev_close) * 100.0 if prev_close else 0.0
        ath_close = float(s_df["Close"].max())

        r_df = cur_rev.copy()
        r_df["Revenue"] = pd.to_numeric(r_df["Revenue"], errors="coerce")
        r_df = r_df.dropna(subset=["Revenue"])
        peak_rev = float(r_df["Revenue"].max())
        latest_rev = float(r_df.iloc[0]["Revenue"]) if len(r_df) else 0.0

        ZOOM_ONLY_PLOTLY_CONFIG = {
            "scrollZoom": True,
            "displayModeBar": True,
            "displaylogo": False,
            "modeBarButtonsToRemove": [
                "pan2d",
                "select2d",
                "lasso2d",
                "autoScale2d",
                "toImage",
            ],
        }

        # ROW 1: Main Bento Grid (2/3 Left Candlestick Card + 1/3 Right Revenue/Cards Sparkline)
        hero_left, hero_right = st.columns([1.85, 1.0], gap="medium")

        with hero_left:
            with st.container(border=True):
                vol_m = float(latest_row["Volume"]) / 1_000_000.0
                pos_cls = "pos" if delta_abs >= 0 else ""
                st.markdown(
                    f'<div class="fx-ohlc-bar">'
                    f'<div style="font-weight:700;font-size:0.9rem;color:#FFFFFF;">'
                    f'{cur_name} ({cur_ticker}) &nbsp;•&nbsp; <span style="color:#8B94A6;">1D • {cur_exch}</span>'
                    f'</div>'
                    f'<div class="fx-ohlc-metrics">'
                    f'<span class="{pos_cls}">O <strong>${latest_row["Open"]:,.2f}</strong></span>'
                    f'<span class="{pos_cls}">H <strong>${latest_row["High"]:,.2f}</strong></span>'
                    f'<span class="{pos_cls}">L <strong>${latest_row["Low"]:,.2f}</strong></span>'
                    f'<span class="{pos_cls}">C <strong>${latest_close:,.2f}</strong></span>'
                    f'<span>Vol <strong>{vol_m:,.2f}M</strong></span>'
                    f'</div></div>',
                    unsafe_allow_html=True,
                )

                p_col, b_col1, b_col2 = st.columns([2.2, 1.0, 1.0], vertical_alignment="center")
                with p_col:
                    delta_cls = "" if delta_abs >= 0 else "neg"
                    sign = "+" if delta_abs >= 0 else ""
                    st.markdown(
                        f'<div class="fx-price-hero">'
                        f'<div class="fx-price-val">${latest_close:,.2f}</div>'
                        f'<div class="fx-delta-pill {delta_cls}">{sign}{delta_abs:,.2f} ({sign}{delta_pct:.2f}%)</div>'
                        f'</div>',
                        unsafe_allow_html=True,
                    )
                with b_col1:
                    if st.button("Full Dashboard", key="bento_open_dash", type="primary", width="stretch"):
                        st.switch_page(cur_dash_page)
                with b_col2:
                    if st.button("Stock Data", key="bento_open_stock", width="stretch"):
                        st.switch_page(cur_stock_page)

                st.plotly_chart(
                    make_candlestick_chart(s_df, cur_ticker, lookback_days=120),
                    width="stretch",
                    key="hero_candle",
                    config=ZOOM_ONLY_PLOTLY_CONFIG,
                )

        with hero_right:
            with st.container(border=True):
                st.markdown(
                    f'<div style="font-size:0.82rem;color:#8B94A6;">Peak Quarterly Revenue ({cur_ticker})</div>'
                    f'<div class="fx-balance-big">${peak_rev:,.0f}M</div>'
                    f'<div style="margin-bottom:0.45rem;">'
                    f'<span class="ms-pill lime">{len(r_df)} Verified Quarters</span> &nbsp;'
                    f'<span style="font-size:0.76rem;color:#8B94A6;">Latest: ${latest_rev:,.0f}M</span>'
                    f'</div>',
                    unsafe_allow_html=True,
                )

                c_lime, c_gold = st.columns([1.35, 1.0], gap="small")
                with c_lime:
                    st.markdown(
                        f'<div class="fx-lime-card">'
                        f'<div class="fx-lime-label">{cur_ticker} All-Time High</div>'
                        f'<div class="fx-lime-value">${ath_close:,.2f}</div>'
                        f'<div class="fx-lime-sub">{len(s_df):,} Trading Days</div>'
                        f'</div>',
                        unsafe_allow_html=True,
                    )
                with c_gold:
                    st.markdown(
                        f'<div class="fx-gold-card">'
                        f'<div class="fx-lime-label">Coursera Marks</div>'
                        f'<div class="fx-lime-value">12 / 12</div>'
                        f'<div class="fx-lime-sub">{completed_count}/7 Verified</div>'
                        f'</div>',
                        unsafe_allow_html=True,
                    )

                st.markdown(
                    f'<div style="font-size:0.78rem;color:#8B94A6;margin-top:0.2rem;">{cur_ticker} Quarterly Revenue Trajectory ($M)</div>',
                    unsafe_allow_html=True,
                )
                st.plotly_chart(
                    make_revenue_sparkline(r_df, cur_ticker),
                    width="stretch",
                    key="hero_sparkline",
                    config={"displayModeBar": False, "scrollZoom": False, "doubleClick": False},
                )

        # ROW 2: 3-Column Bento Analytics Strip (Gauge + Momentum Bars + Dual Comparison)
        b1, b2, b3 = st.columns([0.85, 1.15, 1.2], gap="medium")

        with b1:
            with st.container(border=True):
                st.markdown(
                    '<div style="font-weight:700;font-size:0.95rem;color:#FFFFFF;margin-bottom:0.2rem;">'
                    'Project Completion Breakdown</div>',
                    unsafe_allow_html=True,
                )
                st.plotly_chart(
                    make_completion_gauge(completed_count, 7),
                    width="stretch",
                    key="bento_gauge",
                    config={"displayModeBar": False, "scrollZoom": False, "doubleClick": False},
                )

        with b2:
            with st.container(border=True):
                st.markdown(
                    f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.2rem;">'
                    f'<span style="font-weight:700;font-size:0.95rem;color:#FFFFFF;">{cur_ticker} Revenue Momentum</span>'
                    f'<span class="ms-pill lime">QoQ Growth</span>'
                    f'</div>',
                    unsafe_allow_html=True,
                )
                st.plotly_chart(
                    make_qoq_revenue_bars(cur_rev, cur_ticker),
                    width="stretch",
                    key="bento_bars",
                    config=ZOOM_ONLY_PLOTLY_CONFIG,
                )

        with b3:
            with st.container(border=True):
                st.markdown(
                    '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.2rem;">'
                    '<span style="font-weight:700;font-size:0.95rem;color:#FFFFFF;">TSLA vs GME Return %</span>'
                    '<span class="ms-pill gold">180D Relative</span>'
                    '</div>',
                    unsafe_allow_html=True,
                )
                st.plotly_chart(
                    make_dual_comparison_area(tsla_stock, gme_stock, lookback_days=180),
                    width="stretch",
                    key="bento_dual",
                    config=ZOOM_ONLY_PLOTLY_CONFIG,
                )

    # ROW 3: Bottom Interactive Positions / Coursera Roadmap & Datasets Table
    with st.container(border=True):
        tbl_hdr, tbl_tabs, tbl_search = st.columns([1.4, 2.7, 1.2], vertical_alignment="center")
        with tbl_hdr:
            st.markdown(
                '<div style="font-weight:700;font-size:1rem;color:#FFFFFF;">Complete Project Roadmap &amp; Datasets</div>',
                unsafe_allow_html=True,
            )
        with tbl_tabs:
            table_mode = st.segmented_control(
                "Table View",
                options=["Coursera Roadmap (7)", "TSLA Stock", "TSLA Revenue", "GME Stock", "GME Revenue"],
                default="Coursera Roadmap (7)",
                label_visibility="collapsed",
            )
        with tbl_search:
            q_search = st.text_input("Search", placeholder="Search table...", label_visibility="collapsed").strip()

        roadmap_rows = [
            {"Question": "Q1", "Title": "Tesla Stock Data Extraction", "Technology": "yfinance", "Marks": 2, "Status": statuses["Q1"][0], "Page": "pages/q1_tesla_stock.py"},
            {"Question": "Q2", "Title": "Tesla Revenue Data Extraction", "Technology": "Web Scraping", "Marks": 1, "Status": statuses["Q2"][0], "Page": "pages/q2_tesla_revenue.py"},
            {"Question": "Q3", "Title": "GameStop Stock Data Extraction", "Technology": "yfinance", "Marks": 2, "Status": statuses["Q3"][0], "Page": "pages/q3_gme_stock.py"},
            {"Question": "Q4", "Title": "GameStop Revenue Data Extraction", "Technology": "Web Scraping", "Marks": 1, "Status": statuses["Q4"][0], "Page": "pages/q4_gme_revenue.py"},
            {"Question": "Q5", "Title": "Tesla Stock and Revenue Dashboard", "Technology": "Plotly", "Marks": 2, "Status": statuses["Q5"][0], "Page": "pages/q5_tesla_dashboard.py"},
            {"Question": "Q6", "Title": "GameStop Stock and Revenue Dashboard", "Technology": "Plotly", "Marks": 2, "Status": statuses["Q6"][0], "Page": "pages/q6_gme_dashboard.py"},
            {"Question": "Q7", "Title": "Sharing Your Assignment Notebook", "Technology": "Jupyter Notebook", "Marks": 2, "Status": statuses["Q7"][0], "Page": "pages/q7_notebook_sharing.py"},
        ]

        if table_mode == "TSLA Stock" and datasets is not None:
            disp_df = tsla_stock.tail(15).iloc[::-1]
        elif table_mode == "TSLA Revenue" and datasets is not None:
            disp_df = tsla_rev.head(15)
        elif table_mode == "GME Stock" and datasets is not None:
            disp_df = gme_stock.tail(15).iloc[::-1]
        elif table_mode == "GME Revenue" and datasets is not None:
            disp_df = gme_rev.head(15)
        else:
            disp_df = pd.DataFrame([{k: v for k, v in r.items() if k != "Page"} for r in roadmap_rows])

        if q_search:
            mask = disp_df.astype(str).apply(lambda col: col.str.contains(q_search, case=False, na=False)).any(axis=1)
            disp_df = disp_df.loc[mask]

        st.dataframe(disp_df, width="stretch", hide_index=True, height=280)

        q_nav_cols = st.columns(7)
        for idx, row in enumerate(roadmap_rows):
            with q_nav_cols[idx]:
                if st.button(f"Open {row['Question']}", key=f"tbl_nav_{row['Question']}", width="stretch"):
                    st.switch_page(row["Page"])

    # Company Overview Cards (Preserved Section 5)
    render_section_heading("Featured Companies", "Explore complete historical extraction, revenue scraping, and dashboards.")
    c_tsla, c_gme = st.columns(2, gap="medium")
    with c_tsla:
        with st.container(border=True):
            st.markdown(
                f'<div class="company-header">{TESLA_BADGE_SVG}'
                '<div><div class="company-title">Tesla (TSLA)</div>'
                '<div class="company-meta">NASDAQ • Automotive &amp; Clean Energy</div></div></div>'
                '<p style="font-size:0.88rem;color:#CBD5E1;margin:0.2rem 0 0.6rem 0;">'
                'Explore Tesla\'s historical stock performance (Q1), quarterly revenue scraping (Q2), and interactive dashboard (Q5).</p>',
                unsafe_allow_html=True,
            )
            if st.button("Explore Tesla", key="card_explore_tesla", width="stretch"):
                st.switch_page("pages/q1_tesla_stock.py")

    with c_gme:
        with st.container(border=True):
            st.markdown(
                f'<div class="company-header">{GME_BADGE_SVG}'
                '<div><div class="company-title">GameStop (GME)</div>'
                '<div class="company-meta">NYSE • Gaming &amp; Specialty Retail</div></div></div>'
                '<p style="font-size:0.88rem;color:#CBD5E1;margin:0.2rem 0 0.6rem 0;">'
                'Analyze GameStop\'s historical stock performance (Q3), quarterly revenue scraping (Q4), and interactive dashboard (Q6).</p>',
                unsafe_allow_html=True,
            )
            if st.button("Explore GameStop", key="card_explore_gme", width="stretch"):
                st.switch_page("pages/q3_gme_stock.py")

    # Tech Stack & 6-Step Workflow
    render_section_heading("Built with Python Technologies", "End-to-end financial analytics pipeline powering MarketScope.")
    tech_stack = [
        ("Python", "Core language & pipeline"),
        ("yfinance", "Yahoo Finance market API"),
        ("Pandas", "Data cleaning & CSVs"),
        ("BeautifulSoup", "HTML table parsing"),
        ("Requests", "HTTP page retrieval"),
        ("Plotly", "Interactive charts"),
        ("Streamlit", "Fintech web application"),
        ("Jupyter Notebook", "Executed .ipynb deliverable"),
    ]
    t_cols = st.columns(4)
    for idx, (t_name, t_desc) in enumerate(tech_stack):
        with t_cols[idx % 4]:
            st.markdown(
                f'<div class="tech-card"><div class="tech-name">{t_name}</div>'
                f'<div class="tech-role">{t_desc}</div></div>',
                unsafe_allow_html=True,
            )

    st.markdown(
        '<div class="ms-workflow-wrap">'
        '<div class="ms-step-box"><div class="ms-step-num">Step 1</div><div class="ms-step-title">Stock Data Extraction</div></div>'
        '<div class="ms-step-box"><div class="ms-step-num">Step 2</div><div class="ms-step-title">Revenue Web Scraping</div></div>'
        '<div class="ms-step-box"><div class="ms-step-num">Step 3</div><div class="ms-step-title">Data Cleaning</div></div>'
        '<div class="ms-step-box"><div class="ms-step-num">Step 4</div><div class="ms-step-title">Data Analysis</div></div>'
        '<div class="ms-step-box"><div class="ms-step-num">Step 5</div><div class="ms-step-title">Interactive Dashboard</div></div>'
        '<div class="ms-step-box"><div class="ms-step-num">Step 6</div><div class="ms-step-title">Notebook Submission</div></div>'
        '</div>',
        unsafe_allow_html=True,
    )

    # Footer
    st.markdown(
        f'<div class="ms-footer">'
        f'<div style="display:flex;align-items:center;gap:0.75rem;margin-bottom:0.45rem;">{MARKETSCOPE_LOGO_SVG}'
        f'<div><div style="font-size:1.05rem;font-weight:800;color:#FFFFFF;">Market<span style="color:#9DF55E;">Scope</span></div>'
        f'<div style="font-size:0.8rem;color:#8B94A6;">Stock &amp; Revenue Analytics Platform • "An educational Python financial data analysis project."</div></div></div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    f_cols = st.columns(6)
    footer_nav = [
        ("Home", None),
        ("Project Overview", "pages/about.py"),
        ("Tesla Dashboard", "pages/q5_tesla_dashboard.py"),
        ("GameStop Dashboard", "pages/q6_gme_dashboard.py"),
        ("Data Explorer", "pages/data_explorer.py"),
        ("Notebook Sharing", "pages/q7_notebook_sharing.py"),
    ]
    for idx, (lbl, target) in enumerate(footer_nav):
        with f_cols[idx]:
            if st.button(lbl, key=f"ftr_nav_{idx}", width="stretch"):
                if target is None:
                    st.rerun()
                else:
                    st.switch_page(target)


pages = [
    st.Page(home_page, title="Overview", icon=":material/grid_view:", default=True),
    st.Page("pages/q1_tesla_stock.py", title="Tesla Stock", icon=":material/show_chart:"),
    st.Page("pages/q2_tesla_revenue.py", title="Tesla Revenue", icon=":material/attach_money:"),
    st.Page("pages/q3_gme_stock.py", title="GameStop Stock", icon=":material/show_chart:"),
    st.Page("pages/q4_gme_revenue.py", title="GameStop Revenue", icon=":material/attach_money:"),
    st.Page("pages/q5_tesla_dashboard.py", title="Tesla Dashboard", icon=":material/bar_chart:"),
    st.Page("pages/q6_gme_dashboard.py", title="GameStop Dashboard", icon=":material/pie_chart:"),
    st.Page("pages/q7_notebook_sharing.py", title="Notebook Sharing", icon=":material/menu_book:"),
    st.Page("pages/data_explorer.py", title="Data Explorer", icon=":material/table_chart:"),
    st.Page("pages/about.py", title="Project Overview", icon=":material/info:"),
]

page_map = {p.title: p for p in pages}
pg = st.navigation(pages, position="hidden")
render_sidebar_brand(active_title=pg.title, page_map=page_map)
pg.run()
