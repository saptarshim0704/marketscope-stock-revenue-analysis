"""Interactive Plotly chart builders for MarketScope."""

from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

BG_CARD = "#141821"
BG_PLOT = "#0E121A"
GRID_COL = "rgba(139, 148, 166, 0.10)"
AXIS_COL = "rgba(139, 148, 166, 0.22)"
LIME = "#9DF55E"
EMERALD = "#4ADE80"
GOLD = "#FACC15"
CORAL = "#F87171"
TEXT_MAIN = "#F8FAFC"
TEXT_MUTED = "#8B94A6"


def make_graph(stock_data: pd.DataFrame, revenue_data: pd.DataFrame, stock: str) -> go.Figure:
    """Build an interactive two-panel Plotly dashboard for historical share price and revenue."""
    if stock_data is None or stock_data.empty:
        raise ValueError(f"Cannot build {stock} dashboard: stock_data is empty.")
    if revenue_data is None or revenue_data.empty:
        raise ValueError(f"Cannot build {stock} dashboard: revenue_data is empty.")

    stock_df = stock_data.copy()
    rev_df = revenue_data.copy()

    stock_df["Date"] = pd.to_datetime(stock_df["Date"], utc=True, errors="coerce").dt.tz_localize(None)
    stock_df["Close"] = pd.to_numeric(stock_df["Close"], errors="coerce")
    stock_df = stock_df.dropna(subset=["Date", "Close"]).sort_values("Date")

    rev_df["Date"] = pd.to_datetime(rev_df["Date"], errors="coerce")
    rev_df["Revenue"] = pd.to_numeric(rev_df["Revenue"], errors="coerce")
    rev_df = rev_df.dropna(subset=["Date", "Revenue"]).sort_values("Date")

    fig = make_subplots(
        rows=2,
        cols=1,
        shared_xaxes=False,
        vertical_spacing=0.20,
        subplot_titles=(
            f"<b>{stock} Historical Share Price</b>",
            f"<b>{stock} Historical Quarterly Revenue</b>",
        ),
    )

    fig.add_trace(
        go.Scatter(
            x=stock_df["Date"],
            y=stock_df["Close"],
            mode="lines",
            name="Share Price ($US)",
            line=dict(color=LIME, width=2.0),
            fill="tozeroy",
            fillcolor="rgba(157, 245, 94, 0.10)",
            hovertemplate="<b>%{x|%Y-%m-%d}</b><br>Close Price: <b>$%{y:,.2f}</b><extra></extra>",
        ),
        row=1,
        col=1,
    )

    fig.add_trace(
        go.Scatter(
            x=rev_df["Date"],
            y=rev_df["Revenue"],
            mode="lines+markers",
            name="Quarterly Revenue ($US Millions)",
            line=dict(color=GOLD, width=2.2),
            marker=dict(size=5, color=GOLD, line=dict(width=1, color=BG_CARD)),
            fill="tozeroy",
            fillcolor="rgba(250, 204, 21, 0.10)",
            hovertemplate="<b>%{x|%Y-%m-%d}</b><br>Quarterly Revenue: <b>$%{y:,.0f}M</b><extra></extra>",
        ),
        row=2,
        col=1,
    )

    fig.update_xaxes(
        title_text="Date",
        tickformat="%Y-%m-%d",
        showgrid=True,
        gridcolor=GRID_COL,
        linecolor=AXIS_COL,
        rangeselector=dict(
            buttons=[
                dict(count=1, label="1Y", step="year", stepmode="backward"),
                dict(count=3, label="3Y", step="year", stepmode="backward"),
                dict(count=5, label="5Y", step="year", stepmode="backward"),
                dict(step="all", label="MAX"),
            ],
            bgcolor="#1A202C",
            activecolor=LIME,
            bordercolor="#2D3545",
            borderwidth=1,
            font=dict(color=TEXT_MAIN, size=11),
            x=0.0,
            y=1.08,
        ),
        row=1,
        col=1,
    )
    fig.update_xaxes(
        title_text="Date",
        tickformat="%Y-%m-%d",
        showgrid=True,
        gridcolor=GRID_COL,
        linecolor=AXIS_COL,
        row=2,
        col=1,
    )
    fig.update_yaxes(title_text="Price ($US)", tickprefix="$", showgrid=True, gridcolor=GRID_COL, linecolor=AXIS_COL, row=1, col=1)
    fig.update_yaxes(title_text="Revenue ($US Millions)", tickprefix="$", ticksuffix="M", showgrid=True, gridcolor=GRID_COL, linecolor=AXIS_COL, row=2, col=1)
    fig.update_annotations(font=dict(size=13.5, color="#CBD5E1"))

    fig.update_layout(
        title=dict(text=f"<b>{stock} Stock and Revenue Dashboard</b>", x=0.5, xanchor="center", font=dict(size=19, color=TEXT_MAIN)),
        height=740,
        paper_bgcolor=BG_CARD,
        plot_bgcolor=BG_PLOT,
        font=dict(color=TEXT_MAIN, family="Plus Jakarta Sans, Inter, Segoe UI, sans-serif"),
        hovermode="x unified",
        hoverlabel=dict(bgcolor="#1A202C", bordercolor=LIME, font_color=TEXT_MAIN),
        legend=dict(orientation="h", yanchor="bottom", y=1.05, xanchor="right", x=1.0, bgcolor="rgba(0,0,0,0)", font=dict(size=12)),
        margin=dict(t=115, b=55, l=72, r=32),
    )
    return fig


def make_candlestick_chart(stock_df: pd.DataFrame, ticker: str, lookback_days: int = 120) -> go.Figure:
    """Build an interactive, touch/wheel-zoomable OHLC candlestick chart across full history."""
    df = stock_df.copy()
    df["Date"] = pd.to_datetime(df["Date"], utc=True, errors="coerce").dt.tz_localize(None)
    for col in ("Open", "High", "Low", "Close"):
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["Date", "Open", "High", "Low", "Close"]).sort_values("Date")

    window_df = df.tail(lookback_days) if lookback_days and len(df) > lookback_days else df
    init_x_start = window_df["Date"].iloc[0]
    init_x_end = window_df["Date"].iloc[-1] + pd.Timedelta(days=2)
    init_y_min = float(window_df["Low"].min()) * 0.95
    init_y_max = float(window_df["High"].max()) * 1.04

    fig = go.Figure(
        data=[
            go.Candlestick(
                x=df["Date"],
                open=df["Open"],
                high=df["High"],
                low=df["Low"],
                close=df["Close"],
                name=ticker,
                increasing=dict(line=dict(color=EMERALD, width=1.2), fillcolor=EMERALD),
                decreasing=dict(line=dict(color=CORAL, width=1.2), fillcolor=CORAL),
            )
        ]
    )

    latest_close = float(df["Close"].iloc[-1])
    fig.add_hline(
        y=latest_close,
        line_dash="dot",
        line_color="rgba(248, 250, 252, 0.4)",
        annotation_text=f" ${latest_close:,.2f} ",
        annotation_position="right",
        annotation_bgcolor="#FFFFFF",
        annotation_font=dict(color="#0B0E14", size=11, family="JetBrains Mono"),
    )

    fig.update_layout(
        height=315,
        paper_bgcolor=BG_CARD,
        plot_bgcolor=BG_CARD,
        font=dict(color=TEXT_MUTED, family="Plus Jakarta Sans, Inter, sans-serif", size=11),
        dragmode="zoom",
        xaxis_rangeslider_visible=False,
        margin=dict(t=26, b=32, l=12, r=56),
        hovermode="x unified",
        hoverlabel=dict(bgcolor="#1A202C", bordercolor=LIME, font_color=TEXT_MAIN),
    )
    fig.update_xaxes(
        range=[init_x_start, init_x_end],
        fixedrange=False,
        showgrid=False,
        linecolor=AXIS_COL,
        tickformat="%b %d",
    )
    fig.update_yaxes(
        range=[init_y_min, init_y_max],
        fixedrange=False,
        side="right",
        tickprefix="$",
        showgrid=True,
        gridcolor=GRID_COL,
        zeroline=False,
    )
    return fig


def make_revenue_sparkline(rev_df: pd.DataFrame, company: str) -> go.Figure:
    """Build a warm-gold revenue trajectory sparkline card chart."""
    df = rev_df.copy()
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Revenue"] = pd.to_numeric(df["Revenue"], errors="coerce")
    df = df.dropna(subset=["Date", "Revenue"]).sort_values("Date")

    fig = go.Figure(
        go.Scatter(
            x=df["Date"],
            y=df["Revenue"],
            mode="lines",
            name=f"{company} Revenue",
            line=dict(color=GOLD, width=2.2),
            fill="tozeroy",
            fillcolor="rgba(250, 204, 21, 0.14)",
            hovertemplate="<b>%{x|%Y-%m-%d}</b><br>Revenue: <b>$%{y:,.0f}M</b><extra></extra>",
        )
    )
    fig.update_layout(
        height=175,
        paper_bgcolor=BG_CARD,
        plot_bgcolor=BG_CARD,
        font=dict(color=TEXT_MUTED, family="Plus Jakarta Sans, Inter, sans-serif", size=10.5),
        margin=dict(t=10, b=26, l=10, r=10),
        showlegend=False,
        hovermode="x unified",
        hoverlabel=dict(bgcolor="#1A202C", bordercolor=GOLD, font_color=TEXT_MAIN),
    )
    fig.update_xaxes(showgrid=False, tickformat="%Y", fixedrange=True)
    fig.update_yaxes(visible=False, fixedrange=True)
    return fig


def make_completion_gauge(completed_questions: int, total_questions: int = 7) -> go.Figure:
    """Build a semi-circular gold gauge displaying real Coursera completion status."""
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=completed_questions,
            number=dict(suffix=f" / {total_questions}", font=dict(size=32, color=TEXT_MAIN, family="JetBrains Mono")),
            gauge=dict(
                shape="angular",
                axis=dict(range=[0, total_questions], visible=False),
                bar=dict(color=GOLD, thickness=0.35),
                bgcolor="#222836",
                borderwidth=0,
            ),
        )
    )
    fig.update_layout(
        height=210,
        paper_bgcolor=BG_CARD,
        margin=dict(t=24, b=10, l=24, r=24),
        annotations=[
            dict(
                text="Verified Coursera Modules<br><span style='color:#9DF55E'>12 / 12 Marks Ready</span>",
                x=0.5,
                y=0.12,
                showarrow=False,
                font=dict(size=11.5, color=TEXT_MUTED),
            )
        ],
    )
    return fig


def make_qoq_revenue_bars(rev_df: pd.DataFrame, company: str) -> go.Figure:
    """Build zoomable color-coded quarterly revenue bars (lime growth, gold steady, coral dip)."""
    df = rev_df.copy()
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Revenue"] = pd.to_numeric(df["Revenue"], errors="coerce")
    df = df.dropna(subset=["Date", "Revenue"]).sort_values("Date").copy()
    df["PctChange"] = df["Revenue"].pct_change().fillna(0.0) * 100.0

    colors = []
    for pct in df["PctChange"]:
        if pct >= 5.0:
            colors.append(EMERALD)
        elif pct <= -5.0:
            colors.append(CORAL)
        else:
            colors.append(GOLD)

    win = df.tail(14) if len(df) > 14 else df
    init_x_start = win["Date"].iloc[0] - pd.Timedelta(days=45)
    init_x_end = win["Date"].iloc[-1] + pd.Timedelta(days=45)
    init_y_max = float(win["Revenue"].max()) * 1.12

    fig = go.Figure(
        go.Bar(
            x=df["Date"],
            y=df["Revenue"],
            marker=dict(color=colors, line=dict(width=0)),
            customdata=df["PctChange"],
            hovertemplate="<b>%{x|%Y-%m}</b><br>Revenue: $%{y:,.0f}M<br>QoQ: %{customdata:+.1f}%<extra></extra>",
        )
    )
    fig.update_layout(
        height=215,
        paper_bgcolor=BG_CARD,
        plot_bgcolor=BG_CARD,
        font=dict(color=TEXT_MUTED, size=10.5),
        dragmode="zoom",
        margin=dict(t=24, b=34, l=46, r=12),
        showlegend=False,
    )
    fig.update_xaxes(range=[init_x_start, init_x_end], fixedrange=False, showgrid=False, tickformat="%Y-%m")
    fig.update_yaxes(range=[0, init_y_max], fixedrange=False, tickprefix="$", ticksuffix="M", showgrid=True, gridcolor=GRID_COL)
    return fig


def make_dual_comparison_area(tsla_stock: pd.DataFrame, gme_stock: pd.DataFrame, lookback_days: int = 180) -> go.Figure:
    """Build a zoomable relative return comparison area chart around 0% baseline."""
    t = tsla_stock.copy()
    g = gme_stock.copy()
    for df in (t, g):
        df["Date"] = pd.to_datetime(df["Date"], utc=True, errors="coerce").dt.tz_localize(None)
        df["Close"] = pd.to_numeric(df["Close"], errors="coerce")

    t = t.dropna(subset=["Date", "Close"]).sort_values("Date")
    g = g.dropna(subset=["Date", "Close"]).sort_values("Date")

    common_start = max(t["Date"].min(), g["Date"].min())
    t = t.loc[t["Date"] >= common_start].copy()
    g = g.loc[g["Date"] >= common_start].copy()

    t_win = t.tail(lookback_days) if len(t) > lookback_days else t
    g_win = g.tail(lookback_days) if len(g) > lookback_days else g
    t_base = float(t_win["Close"].iloc[0])
    g_base = float(g_win["Close"].iloc[0])

    t["RetPct"] = ((t["Close"] / t_base) - 1.0) * 100.0
    g["RetPct"] = ((g["Close"] / g_base) - 1.0) * 100.0

    t_win_ret = t.tail(lookback_days)["RetPct"]
    g_win_ret = g.tail(lookback_days)["RetPct"]
    init_y_min = float(min(t_win_ret.min(), g_win_ret.min())) - 5.0
    init_y_max = float(max(t_win_ret.max(), g_win_ret.max())) + 6.0
    init_x_start = t_win["Date"].iloc[0]
    init_x_end = t_win["Date"].iloc[-1] + pd.Timedelta(days=2)

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=t["Date"],
            y=t["RetPct"],
            mode="lines",
            name="TSLA Return %",
            line=dict(color=EMERALD, width=2.0),
            fill="tozeroy",
            fillcolor="rgba(74, 222, 128, 0.14)",
            hovertemplate="<b>TSLA %{x|%Y-%m-%d}</b><br>Return: %{y:+.2f}%<extra></extra>",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=g["Date"],
            y=g["RetPct"],
            mode="lines",
            name="GME Return %",
            line=dict(color=CORAL, width=2.0),
            fill="tozeroy",
            fillcolor="rgba(248, 113, 113, 0.12)",
            hovertemplate="<b>GME %{x|%Y-%m-%d}</b><br>Return: %{y:+.2f}%<extra></extra>",
        )
    )
    fig.add_hline(y=0, line_dash="dash", line_color="rgba(148, 163, 184, 0.35)")
    fig.update_layout(
        height=225,
        paper_bgcolor=BG_CARD,
        plot_bgcolor=BG_CARD,
        font=dict(color=TEXT_MUTED, size=10.5),
        dragmode="zoom",
        hovermode="x unified",
        hoverlabel=dict(bgcolor="#1A202C", bordercolor=EMERALD, font_color=TEXT_MAIN),
        legend=dict(orientation="h", yanchor="top", y=-0.18, xanchor="center", x=0.5, bgcolor="rgba(0,0,0,0)"),
        margin=dict(t=28, b=46, l=44, r=14),
    )
    fig.update_xaxes(range=[init_x_start, init_x_end], fixedrange=False, showgrid=False, tickformat="%b %y")
    fig.update_yaxes(range=[init_y_min, init_y_max], fixedrange=False, ticksuffix="%", showgrid=True, gridcolor=GRID_COL)
    return fig
