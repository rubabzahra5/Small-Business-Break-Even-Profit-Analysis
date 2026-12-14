"""Small Business Break-Even & Profit Analysis — Streamlit edition.

A friendly Real Analysis academic project showing how linear cost, revenue,
and profit functions help a small business find its break-even point.
"""

from __future__ import annotations

import csv
import io
import math
from typing import Iterable

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from finance import FinancialResult, calculate_financials, money, percent


# ---------------------------------------------------------------------------
# Sample businesses (hypothetical, illustrative data)
# ---------------------------------------------------------------------------

PRESETS = {
    "Bakery": {
        "fixed_costs": 240_000.0,
        "selling_price": 450.0,
        "variable_cost": 260.0,
        "quantity": 1_800.0,
        "description": "A neighbourhood bakery selling cakes, bread, and pastries.",
        "emoji": "🥐",
    },
    "Coffee shop": {
        "fixed_costs": 320_000.0,
        "selling_price": 650.0,
        "variable_cost": 380.0,
        "quantity": 1_600.0,
        "description": "A small café selling coffee and light snacks.",
        "emoji": "☕",
    },
    "Clothing store": {
        "fixed_costs": 450_000.0,
        "selling_price": 2_500.0,
        "variable_cost": 1_500.0,
        "quantity": 700.0,
        "description": "A boutique selling ready-made clothing items.",
        "emoji": "👕",
    },
}

PAGES = [
    "🏠 Home",
    "🧮 Calculator",
    "📊 Dashboard",
    "📈 Charts",
    "🥐 Case study",
    "∑ Mathematical analysis",
    "💡 Insights",
    "ℹ️ About project",
]

TEAL = "#0f766e"
TEAL_LIGHT = "#14b8a6"
CORAL = "#f97362"
YELLOW = "#facc15"
NAVY = "#12324a"
INK = "#183244"


# ---------------------------------------------------------------------------
# State helpers
# ---------------------------------------------------------------------------


def initialise_state() -> None:
    defaults = {
        "page": PAGES[0],
        "preset_name": "Bakery",
        "fixed_costs": PRESETS["Bakery"]["fixed_costs"],
        "selling_price": PRESETS["Bakery"]["selling_price"],
        "variable_cost": PRESETS["Bakery"]["variable_cost"],
        "quantity": PRESETS["Bakery"]["quantity"],
        "case_fixed_costs": PRESETS["Bakery"]["fixed_costs"],
        "case_selling_price": PRESETS["Bakery"]["selling_price"],
        "case_variable_cost": PRESETS["Bakery"]["variable_cost"],
        "case_quantity": PRESETS["Bakery"]["quantity"],
        "chart_range": 1.6,
    }
    for key, value in defaults.items():
        st.session_state.setdefault(key, value)


def apply_preset() -> None:
    preset = PRESETS[st.session_state.preset_name]
    st.session_state.fixed_costs = preset["fixed_costs"]
    st.session_state.selling_price = preset["selling_price"]
    st.session_state.variable_cost = preset["variable_cost"]
    st.session_state.quantity = preset["quantity"]


def reset_calculator() -> None:
    st.session_state.preset_name = "Bakery"
    apply_preset()


def reset_case_study() -> None:
    preset = PRESETS["Bakery"]
    st.session_state.case_fixed_costs = preset["fixed_costs"]
    st.session_state.case_selling_price = preset["selling_price"]
    st.session_state.case_variable_cost = preset["variable_cost"]
    st.session_state.case_quantity = preset["quantity"]


def go_to(page: str) -> None:
    st.session_state.page = page


def current_result() -> FinancialResult:
    return calculate_financials(
        st.session_state.fixed_costs,
        st.session_state.selling_price,
        st.session_state.variable_cost,
        st.session_state.quantity,
    )


def case_result() -> FinancialResult:
    return calculate_financials(
        st.session_state.case_fixed_costs,
        st.session_state.case_selling_price,
        st.session_state.case_variable_cost,
        st.session_state.case_quantity,
    )


# ---------------------------------------------------------------------------
# Presentation helpers
# ---------------------------------------------------------------------------


def inject_css() -> None:
    st.markdown(
        """
        <style>
        .stApp {
            background:
                radial-gradient(circle at top left, rgba(250,204,21,.20), transparent 28rem),
                radial-gradient(circle at top right, rgba(20,184,166,.18), transparent 30rem),
                linear-gradient(180deg, #fffdf7 0%, #f3fbf9 48%, #ffffff 100%);
            color: #183244;
        }
        .block-container {max-width: 1180px; padding-top: 1.4rem; padding-bottom: 3rem;}
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0f766e 0%, #115e59 58%, #12324a 100%);
        }
        [data-testid="stSidebar"] * {color: #ffffff !important;}
        [data-testid="stSidebar"] .stRadio label {
            background: rgba(255,255,255,.10);
            border: 1px solid rgba(255,255,255,.16);
            border-radius: 14px;
            padding: .45rem .65rem;
            margin-bottom: .35rem;
        }
        .hero {
            background: linear-gradient(135deg, #0f766e 0%, #0e7490 55%, #12324a 100%);
            border-radius: 30px;
            padding: clamp(1.6rem, 4vw, 3.2rem);
            color: white;
            box-shadow: 0 24px 55px rgba(15,118,110,.25);
            overflow: hidden;
            position: relative;
        }
        .hero:after {
            content: "";
            position: absolute;
            width: 280px; height: 280px;
            border-radius: 50%;
            background: rgba(250,204,21,.28);
            right: -90px; top: -110px;
        }
        .hero h1 {
            color: white;
            font-size: clamp(2.15rem, 5vw, 4.35rem);
            line-height: 1.04;
            margin: .35rem 0 .8rem;
            max-width: 820px;
            position: relative; z-index: 1;
        }
        .hero p {font-size: clamp(1rem, 2vw, 1.25rem); max-width: 760px; position: relative; z-index: 1;}
        .eyebrow {
            display: inline-block;
            background: #facc15; color: #12324a;
            font-weight: 800; letter-spacing: .04em; text-transform: uppercase;
            border-radius: 999px; padding: .35rem .75rem; font-size: .78rem;
            position: relative; z-index: 1;
        }
        .friendly-card {
            background: rgba(255,255,255,.94);
            border: 1px solid rgba(15,118,110,.14);
            border-radius: 22px;
            padding: 1.15rem 1.2rem;
            min-height: 132px;
            box-shadow: 0 12px 30px rgba(18,50,74,.08);
            margin-bottom: 1rem;
        }
        .friendly-card .icon {font-size: 1.75rem; margin-bottom: .35rem;}
        .friendly-card h3 {margin: .1rem 0 .4rem; color: #12324a; font-size: 1.08rem;}
        .friendly-card p {margin: 0; color: #526b7a; line-height: 1.5;}
        .kpi-card {
            background: white;
            border-top: 6px solid #14b8a6;
            border-radius: 20px;
            padding: 1rem;
            min-height: 138px;
            box-shadow: 0 12px 28px rgba(18,50,74,.09);
            margin-bottom: 1rem;
        }
        .kpi-card.coral {border-top-color: #f97362;}
        .kpi-card.yellow {border-top-color: #facc15;}
        .kpi-label {color: #5b7282; font-weight: 700; font-size: .88rem; text-transform: uppercase; letter-spacing: .035em;}
        .kpi-value {color: #12324a; font-size: clamp(1.35rem, 2.4vw, 2rem); font-weight: 850; margin: .35rem 0;}
        .kpi-help {color: #647b89; font-size: .92rem; line-height: 1.42;}
        .verdict {
            border-radius: 26px;
            padding: 1.45rem;
            margin: 1rem 0;
            background: linear-gradient(135deg, #ecfdf5, #fef9c3);
            border: 2px solid rgba(20,184,166,.35);
            box-shadow: 0 16px 36px rgba(15,118,110,.12);
        }
        .verdict.loss {background: linear-gradient(135deg, #fff1f2, #fff7ed); border-color: rgba(249,115,98,.45);}
        .verdict h2 {margin: 0 0 .45rem; color: #12324a; font-size: clamp(1.55rem, 3vw, 2.35rem);}
        .verdict p {margin: 0; color: #435f70; font-size: 1.05rem; line-height: 1.55;}
        .step-label {
            display: inline-block; background: #12324a; color: white;
            border-radius: 999px; padding: .28rem .7rem; font-weight: 800; font-size: .82rem;
        }
        .small-note {color: #647b89; font-size: .94rem; line-height: 1.55;}
        .footer-note {text-align: center; color: #6b8291; padding: 1.5rem 0 .5rem;}
        div[data-testid="stMetric"] {
            background: rgba(255,255,255,.92);
            border: 1px solid rgba(15,118,110,.13);
            border-radius: 18px;
            padding: .9rem 1rem;
            box-shadow: 0 10px 24px rgba(18,50,74,.07);
        }
        .stButton > button, .stDownloadButton > button {
            border-radius: 999px !important;
            font-weight: 800 !important;
            padding: .62rem 1.15rem !important;
        }
        @media (max-width: 700px) {
            .block-container {padding-left: 1rem; padding-right: 1rem;}
            .hero {border-radius: 22px;}
            .friendly-card, .kpi-card {min-height: auto;}
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def page_title(eyebrow: str, title: str, intro: str) -> None:
    st.markdown(f'<span class="step-label">{eyebrow}</span>', unsafe_allow_html=True)
    st.title(title)
    st.markdown(f'<p class="small-note">{intro}</p>', unsafe_allow_html=True)


def friendly_card(icon: str, title: str, text: str) -> None:
    st.markdown(
        f"""
        <div class="friendly-card">
            <div class="icon">{icon}</div>
            <h3>{title}</h3>
            <p>{text}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def kpi_card(label: str, value: str, help_text: str, colour: str = "") -> None:
    st.markdown(
        f"""
        <div class="kpi-card {colour}">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-help">{help_text}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def validation_message(result: FinancialResult) -> bool:
    """Show validation guidance. Return True when break-even is possible."""
    if result.selling_price <= 0:
        st.error("Selling price must be greater than zero. Please enter the price charged for one item.")
        return False
    if result.selling_price <= result.variable_cost:
        st.error(
            "⚠️ **No break-even point is possible with these numbers.** "
            "The selling price must be higher than the variable cost per item. "
            "Otherwise, every sale loses money before fixed costs are even counted."
        )
        st.info(
            f"Right now each item contributes {money(result.contribution_margin)}. "
            "Try raising the selling price or reducing the cost of making one item."
        )
        return False
    if result.quantity <= 0:
        st.warning("Expected sales are zero, so revenue is zero and the business loses its fixed costs.")
    return True


def verdict_card(result: FinancialResult, business_name: str = "This business") -> None:
    if not result.is_valid_break_even or result.break_even_quantity is None:
        st.markdown(
            """
            <div class="verdict loss">
                <h2>⚠️ These numbers cannot break even</h2>
                <p>Each sale must leave some money after its own making cost. Increase the selling price or reduce the variable cost per item.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        return

    profitable = result.profit >= 0
    css_class = "verdict" if profitable else "verdict loss"
    if profitable:
        heading = f"🎉 Sell {result.break_even_quantity:,} items a month to break even"
        message = (
            f"{business_name} expects to sell {result.quantity:,.0f} items, so it is above the "
            f"break-even point and makes <b>{money(result.profit)}</b> monthly profit."
        )
    else:
        missing = max(0, math.ceil((result.break_even_quantity_exact or 0) - result.quantity))
        heading = f"📌 Sell {result.break_even_quantity:,} items a month to break even"
        message = (
            f"{business_name} expects to sell {result.quantity:,.0f} items, so it still needs "
            f"about <b>{missing:,} more items</b> and currently has a monthly loss of "
            f"<b>{money(abs(result.profit))}</b>."
        )

    st.markdown(
        f'<div class="{css_class}"><h2>{heading}</h2><p>{message}</p></div>',
        unsafe_allow_html=True,
    )

    if result.break_even_quantity_exact:
        progress = min(max(result.quantity / result.break_even_quantity_exact, 0.0), 1.0)
        st.progress(progress, text=f"Expected sales compared with break-even: {progress * 100:.0f}%")


# ---------------------------------------------------------------------------
# Exports
# ---------------------------------------------------------------------------


def report_rows(result: FinancialResult) -> list[tuple[str, str]]:
    return [
        ("Fixed costs (monthly)", money(result.fixed_costs)),
        ("Selling price per item", money(result.selling_price)),
        ("Variable cost per item", money(result.variable_cost)),
        ("Expected items sold", f"{result.quantity:,.0f}"),
        ("Contribution margin per item", money(result.contribution_margin)),
        (
            "Break-even quantity (exact)",
            f"{result.break_even_quantity_exact:,.2f}" if result.break_even_quantity_exact is not None else "Not possible",
        ),
        (
            "Break-even quantity (rounded up)",
            f"{result.break_even_quantity:,}" if result.break_even_quantity is not None else "Not possible",
        ),
        ("Break-even revenue", money(result.break_even_revenue)),
        ("Total revenue", money(result.total_revenue)),
        ("Total variable cost", money(result.total_variable_cost)),
        ("Total cost", money(result.total_cost)),
        ("Net profit / (loss)", money(result.profit)),
        ("Profit margin", percent(result.profit_margin)),
        ("Margin of safety", percent(result.margin_of_safety_percent)),
    ]


def make_csv(result: FinancialResult) -> bytes:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Small Business Break-Even & Profit Analysis"])
    writer.writerow(["Metric", "Value"])
    writer.writerows(report_rows(result))
    return output.getvalue().encode("utf-8-sig")


def _pdf_escape(text: str) -> str:
    return text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def make_pdf(result: FinancialResult) -> bytes:
    """Create a small, valid one-page PDF without an extra dependency."""
    lines = [
        "Small Business Break-Even & Profit Analysis",
        "Real Analysis Academic Project",
        "",
        "Financial summary",
        "-----------------",
    ]
    lines.extend(f"{label}: {value}" for label, value in report_rows(result))
    lines.extend(
        [
            "",
            "Key formulas",
            "------------",
            "Contribution margin = Selling price - Variable cost",
            "Break-even quantity = Fixed costs / Contribution margin",
            "Profit = Total revenue - Total cost",
            "",
            "Note: Sample business data in the app is hypothetical and illustrative.",
        ]
    )

    content_lines = ["BT", "/F1 20 Tf", "56 790 Td"]
    for index, line in enumerate(lines):
        safe = _pdf_escape(line.encode("latin-1", "replace").decode("latin-1"))
        if index == 0:
            content_lines.append(f"({safe}) Tj")
            content_lines.append("/F1 12 Tf")
            content_lines.append("0 -28 Td")
        elif line == "":
            content_lines.append("0 -16 Td")
        else:
            content_lines.append(f"({safe}) Tj")
            content_lines.append("0 -21 Td")
    content_lines.append("ET")
    stream = "\n".join(content_lines).encode("latin-1")

    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] "
        b"/Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        b"<< /Length " + str(len(stream)).encode() + b" >>\nstream\n" + stream + b"\nendstream",
    ]

    pdf = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for number, obj in enumerate(objects, start=1):
        offsets.append(len(pdf))
        pdf.extend(f"{number} 0 obj\n".encode())
        pdf.extend(obj)
        pdf.extend(b"\nendobj\n")

    xref_position = len(pdf)
    pdf.extend(f"xref\n0 {len(objects) + 1}\n".encode())
    pdf.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        pdf.extend(f"{offset:010d} 00000 n \n".encode())
    pdf.extend(
        f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\n"
        f"startxref\n{xref_position}\n%%EOF\n".encode()
    )
    return bytes(pdf)


def download_buttons(result: FinancialResult, key_prefix: str) -> None:
    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            "⬇️ Download CSV data",
            data=make_csv(result),
            file_name="break-even-analysis.csv",
            mime="text/csv",
            key=f"{key_prefix}_csv",
            width="stretch",
        )
    with col2:
        st.download_button(
            "⬇️ Download PDF report",
            data=make_pdf(result),
            file_name="break-even-analysis-report.pdf",
            mime="application/pdf",
            key=f"{key_prefix}_pdf",
            width="stretch",
        )


# ---------------------------------------------------------------------------
# Charts
# ---------------------------------------------------------------------------


def chart_layout(fig: go.Figure, title: str, x_title: str = "", y_title: str = "") -> go.Figure:
    fig.update_layout(
        title=title,
        xaxis_title=x_title,
        yaxis_title=y_title,
        template="plotly_white",
        height=470,
        margin=dict(l=45, r=25, t=70, b=55),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
        hovermode="x unified",
        font=dict(color=INK),
    )
    fig.update_xaxes(showgrid=True, gridcolor="rgba(18,50,74,.08)", zeroline=False)
    fig.update_yaxes(showgrid=True, gridcolor="rgba(18,50,74,.08)", tickprefix="Rs. ", separatethousands=True)
    return fig


def quantity_axis(result: FinancialResult) -> list[float]:
    reference = max(result.quantity, result.break_even_quantity_exact or 0, 100)
    max_quantity = reference * float(st.session_state.chart_range)
    return [max_quantity * i / 80 for i in range(81)]


def revenue_cost_chart(result: FinancialResult) -> go.Figure:
    quantities = quantity_axis(result)
    revenue = [result.selling_price * q for q in quantities]
    total_cost = [result.fixed_costs + result.variable_cost * q for q in quantities]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=quantities, y=revenue, name="Money in (revenue)", line=dict(color=TEAL, width=4)))
    fig.add_trace(go.Scatter(x=quantities, y=total_cost, name="Money out (total cost)", line=dict(color=CORAL, width=4)))
    if result.break_even_quantity_exact is not None and result.break_even_revenue is not None:
        fig.add_trace(
            go.Scatter(
                x=[result.break_even_quantity_exact],
                y=[result.break_even_revenue],
                mode="markers+text",
                name="Break-even point",
                text=[f"Break even<br>{result.break_even_quantity:,} items"],
                textposition="top center",
                marker=dict(color=YELLOW, size=17, line=dict(color=NAVY, width=2)),
            )
        )
        fig.add_vline(x=result.break_even_quantity_exact, line_dash="dot", line_color=NAVY)
    return chart_layout(fig, "Money in vs money out", "Items sold per month", "Rupees")


def profit_loss_zone_chart(result: FinancialResult) -> go.Figure:
    quantities = quantity_axis(result)
    revenue = [result.selling_price * q for q in quantities]
    total_cost = [result.fixed_costs + result.variable_cost * q for q in quantities]
    fig = go.Figure()

    if result.break_even_quantity_exact is not None:
        be = result.break_even_quantity_exact
        fig.add_vrect(x0=0, x1=be, fillcolor=CORAL, opacity=0.13, line_width=0,
                      annotation_text="Loss zone", annotation_position="top left")
        fig.add_vrect(x0=be, x1=max(quantities), fillcolor=TEAL_LIGHT, opacity=0.14, line_width=0,
                      annotation_text="Profit zone", annotation_position="top right")

    fig.add_trace(go.Scatter(x=quantities, y=revenue, name="Revenue R(x)", line=dict(color=TEAL, width=4)))
    fig.add_trace(go.Scatter(x=quantities, y=total_cost, name="Total cost C(x)", line=dict(color=CORAL, width=4)))
    if result.break_even_quantity_exact is not None and result.break_even_revenue is not None:
        fig.add_trace(
            go.Scatter(
                x=[result.break_even_quantity_exact],
                y=[result.break_even_revenue],
                mode="markers",
                name="R(x) = C(x)",
                marker=dict(color=YELLOW, size=16, line=dict(color=NAVY, width=2)),
            )
        )
    return chart_layout(fig, "Break-even chart: loss zone and profit zone", "Items sold per month", "Rupees")


def profit_bar_chart(result: FinancialResult) -> go.Figure:
    base = result.quantity if result.quantity > 0 else (result.break_even_quantity_exact or 1000)
    fractions = [0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5]
    quantities = [base * f for f in fractions]
    profits = [
        calculate_financials(result.fixed_costs, result.selling_price, result.variable_cost, q).profit
        for q in quantities
    ]
    labels = [f"{f:.0%}<br>{q:,.0f} items" for f, q in zip(fractions, quantities)]
    colours = [TEAL if value >= 0 else CORAL for value in profits]

    fig = go.Figure(
        go.Bar(
            x=labels,
            y=profits,
            marker_color=colours,
            text=[money(value) for value in profits],
            textposition="outside",
            name="Profit / loss",
        )
    )
    fig.add_hline(y=0, line_color=NAVY, line_width=2)
    fig.update_layout(hovermode="closest")
    return chart_layout(fig, "Profit or loss at different sales levels", "Sales compared with expected sales", "Profit / loss")


def cost_donut_chart(result: FinancialResult) -> go.Figure:
    fig = go.Figure(
        go.Pie(
            labels=["Fixed costs", "Variable costs"],
            values=[result.fixed_costs, result.total_variable_cost],
            hole=0.58,
            marker=dict(colors=[NAVY, CORAL]),
            textinfo="label+percent",
            hovertemplate="%{label}: Rs. %{value:,.0f}<extra></extra>",
        )
    )
    fig.update_layout(
        title="Where does the money go?",
        template="plotly_white",
        height=470,
        margin=dict(l=25, r=25, t=70, b=35),
        legend=dict(orientation="h", yanchor="bottom", y=-0.08, xanchor="center", x=0.5),
        annotations=[dict(text=f"Total cost<br><b>{money(result.total_cost)}</b>", x=0.5, y=0.5, showarrow=False)],
        font=dict(color=INK),
    )
    return fig


def profitability_chart(result: FinancialResult) -> go.Figure:
    quantities = quantity_axis(result)
    profits = [
        calculate_financials(result.fixed_costs, result.selling_price, result.variable_cost, q).profit
        for q in quantities
    ]
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=quantities,
            y=profits,
            name="Profit P(x)",
            fill="tozeroy",
            line=dict(color=TEAL, width=4),
            fillcolor="rgba(20,184,166,.20)",
        )
    )
    fig.add_hline(y=0, line_color=NAVY, line_width=2)
    if result.break_even_quantity_exact is not None:
        fig.add_trace(
            go.Scatter(
                x=[result.break_even_quantity_exact],
                y=[0],
                mode="markers+text",
                name="Profit becomes zero",
                text=["Break even"],
                textposition="top center",
                marker=dict(color=YELLOW, size=16, line=dict(color=NAVY, width=2)),
            )
        )
    fig.add_trace(
        go.Scatter(
            x=[result.quantity],
            y=[result.profit],
            mode="markers+text",
            name="Expected sales",
            text=[f"Expected: {money(result.profit)}"],
            textposition="bottom center",
            marker=dict(color=CORAL, size=14, line=dict(color="white", width=2)),
        )
    )
    return chart_layout(fig, "Profitability: how profit changes with sales", "Items sold per month", "Profit / loss")


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------


def home_page(result: FinancialResult) -> None:
    st.markdown(
        """
        <section class="hero">
            <span class="eyebrow">Real Analysis Academic Project</span>
            <h1>Small Business Break-Even &amp; Profit Analysis</h1>
            <p><b>Transforming business data into smarter financial decisions.</b><br>
            Discover how many items a business must sell before money coming in finally covers money going out.</p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    st.write("")
    col1, col2, col3 = st.columns([1, 1, 2])
    with col1:
        st.button("🧮 Try the calculator", type="primary", on_click=go_to, args=(PAGES[1],), width="stretch")
    with col2:
        st.button("📊 View dashboard", on_click=go_to, args=(PAGES[2],), width="stretch")
    with col3:
        st.caption("Start with a sample bakery, coffee shop, or clothing store — then change the numbers and watch every result update.")

    st.subheader("Today’s snapshot")
    cols = st.columns(4)
    cols[0].metric("Items to break even", f"{result.break_even_quantity:,}" if result.break_even_quantity else "—")
    cols[1].metric("Expected monthly sales", f"{result.quantity:,.0f} items")
    cols[2].metric("Monthly profit", money(result.profit))
    cols[3].metric("Money left per item", money(result.contribution_margin))

    st.subheader("What this project helps a business understand")
    cards = [
        ("🏠", "Fixed costs", "Rent, salaries, and bills that must be paid even when sales are slow."),
        ("🧾", "Variable costs", "Ingredients, packaging, or stock needed for each individual item sold."),
        ("💰", "Revenue", "Money coming in from customers: selling price multiplied by items sold."),
        ("🎯", "Break-even point", "The sales level where revenue exactly equals total cost — no profit, no loss."),
        ("📈", "Profit and loss", "What remains after all fixed and variable costs are subtracted from revenue."),
        ("🧠", "Better decisions", "Test price, cost, and sales changes before making a real business decision."),
    ]
    for row_start in range(0, len(cards), 3):
        cols = st.columns(3)
        for col, (icon, title, text) in zip(cols, cards[row_start:row_start + 3]):
            with col:
                friendly_card(icon, title, text)

    st.info(
        "**Simple idea:** every item leaves a little money after its own making cost. "
        "That leftover is called the **contribution margin**. Break-even happens when all those "
        "small leftovers together finally cover the fixed monthly costs."
    )


def calculator_page(result: FinancialResult) -> None:
    page_title(
        "Break-even calculator",
        "Find the sales target in three easy steps",
        "Choose a sample business, enter four numbers, and read the verdict. Every page in this app uses the same numbers.",
    )

    st.markdown('<span class="step-label">Step 1 · Pick a sample business</span>', unsafe_allow_html=True)
    st.selectbox(
        "Sample business",
        options=list(PRESETS.keys()),
        key="preset_name",
        on_change=apply_preset,
        format_func=lambda name: f"{PRESETS[name]['emoji']} {name}",
        help="These are hypothetical examples for learning and presentation.",
    )
    st.caption(PRESETS[st.session_state.preset_name]["description"] + " Data is illustrative, not from a real business.")

    st.markdown('<span class="step-label">Step 2 · Enter your four numbers</span>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.number_input(
            "🏠 Fixed costs per month (Rs.)",
            min_value=0.0,
            step=1_000.0,
            key="fixed_costs",
            help="Costs paid every month even if nothing is sold, such as rent, salaries, and utilities.",
        )
        st.number_input(
            "🏷️ Selling price per item (Rs.)",
            min_value=0.0,
            step=10.0,
            key="selling_price",
            help="The price one customer pays for one item.",
        )
    with col2:
        st.number_input(
            "🧾 Variable cost per item (Rs.)",
            min_value=0.0,
            step=10.0,
            key="variable_cost",
            help="The cost of making or buying one item, such as ingredients or packaging.",
        )
        st.number_input(
            "🛍️ Expected items sold per month",
            min_value=0.0,
            step=10.0,
            key="quantity",
            help="How many items the business expects to sell in one month.",
        )

    # Recalculate after widgets have updated session state.
    result = current_result()
    valid = validation_message(result)

    st.markdown('<span class="step-label">Step 3 · Read your result</span>', unsafe_allow_html=True)
    verdict_card(result)

    cols = st.columns(4)
    cols[0].metric("Money left per item", money(result.contribution_margin), help="Contribution margin")
    cols[1].metric(
        "Exact break-even",
        f"{result.break_even_quantity_exact:,.2f} items" if result.break_even_quantity_exact is not None else "—",
    )
    cols[2].metric("Break-even revenue", money(result.break_even_revenue))
    cols[3].metric("Monthly profit / loss", money(result.profit))

    if valid:
        st.success(
            f"Each item leaves **{money(result.contribution_margin)}** after its own cost. "
            f"Those leftovers must cover **{money(result.fixed_costs)}** of fixed costs."
        )

    col1, col2 = st.columns([1, 2])
    with col1:
        st.button("↩️ Reset calculator", on_click=reset_calculator, width="stretch")
    with col2:
        st.caption("Reset returns to the default bakery example.")

    st.subheader("Take your results with you")
    download_buttons(result, "calculator")


def dashboard_page(result: FinancialResult) -> None:
    page_title(
        "Financial dashboard",
        "Your business numbers at a glance",
        "These eight indicators update automatically from the calculator inputs.",
    )
    validation_message(result)

    cards = [
        ("Total fixed costs", money(result.fixed_costs), "Monthly costs that stay the same when sales change.", "yellow"),
        ("Variable cost per unit", money(result.variable_cost), "Cost of making or buying one item.", "coral"),
        ("Selling price per unit", money(result.selling_price), "Price charged to the customer for one item.", ""),
        ("Total revenue", money(result.total_revenue), "Money coming in from expected monthly sales.", ""),
        ("Total cost", money(result.total_cost), "Fixed costs plus all variable costs.", "coral"),
        ("Net profit", money(result.profit), "Revenue minus total cost. Negative means a loss.", "yellow"),
        (
            "Break-even quantity",
            f"{result.break_even_quantity:,} items" if result.break_even_quantity is not None else "—",
            "Items that must be sold to cover every cost.",
            "",
        ),
        ("Break-even revenue", money(result.break_even_revenue), "Sales income needed at the break-even point.", "yellow"),
    ]

    for row_start in range(0, len(cards), 4):
        cols = st.columns(4)
        for col, (label, value, help_text, colour) in zip(cols, cards[row_start:row_start + 4]):
            with col:
                kpi_card(label, value, help_text, colour)

    st.subheader("Extra health checks")
    cols = st.columns(4)
    cols[0].metric("Contribution margin", money(result.contribution_margin))
    cols[1].metric("Contribution margin ratio", percent(result.contribution_margin_ratio))
    cols[2].metric("Profit margin", percent(result.profit_margin))
    cols[3].metric("Margin of safety", percent(result.margin_of_safety_percent))

    st.info(
        "**Margin of safety** shows how far expected sales are above break-even. "
        "A larger percentage means sales can fall further before the business starts losing money."
    )
    download_buttons(result, "dashboard")


def charts_page(result: FinancialResult) -> None:
    page_title(
        "Charts & visualisation",
        "See the break-even story",
        "Hover over any chart to inspect values. Change the calculator numbers and all five charts update together.",
    )
    validation_message(result)

    st.slider(
        "Chart range (how far beyond expected sales to draw)",
        min_value=1.2,
        max_value=2.5,
        step=0.1,
        key="chart_range",
        help="A larger range shows more future sales levels.",
    )

    tabs = st.tabs([
        "1 · Money in vs out",
        "2 · Loss & profit zones",
        "3 · Profit bars",
        "4 · Cost split",
        "5 · Profitability",
    ])

    with tabs[0]:
        st.plotly_chart(revenue_cost_chart(result), width="stretch")
        st.info("**How to read this:** the teal revenue line and coral total-cost line cross at the yellow break-even point.")
    with tabs[1]:
        st.plotly_chart(profit_loss_zone_chart(result), width="stretch")
        st.info("**How to read this:** left of break-even is the loss zone; right of break-even is the profit zone.")
    with tabs[2]:
        st.plotly_chart(profit_bar_chart(result), width="stretch")
        st.info("**How to read this:** coral bars below zero are losses. Teal bars above zero are profits.")
    with tabs[3]:
        if result.total_cost > 0:
            st.plotly_chart(cost_donut_chart(result), width="stretch")
        else:
            st.warning("Enter some costs to see the fixed-versus-variable cost split.")
        st.info("**How to read this:** the donut compares fixed monthly costs with the total cost of items sold.")
    with tabs[4]:
        st.plotly_chart(profitability_chart(result), width="stretch")
        st.info("**How to read this:** profit is negative before break-even, zero at break-even, and positive afterwards.")


def case_study_page() -> None:
    page_title(
        "Business case study",
        "A hypothetical neighbourhood bakery",
        "Edit the bakery numbers below. This is an illustrative teaching example, not actual data from a real bakery.",
    )
    st.warning("📌 **Illustrative data:** these figures were created for this academic project and do not describe a real business.")

    col1, col2 = st.columns(2)
    with col1:
        st.number_input("Monthly fixed operating costs (Rs.)", min_value=0.0, step=1_000.0, key="case_fixed_costs")
        st.number_input("Selling price per item (Rs.)", min_value=0.0, step=10.0, key="case_selling_price")
    with col2:
        st.number_input("Cost to make one item (Rs.)", min_value=0.0, step=10.0, key="case_variable_cost")
        st.number_input("Expected items sold each month", min_value=0.0, step=10.0, key="case_quantity")

    result = case_result()
    validation_message(result)
    verdict_card(result, "The bakery")

    rows = [
        ("Monthly fixed operating costs", money(result.fixed_costs)),
        ("Cost per product", money(result.variable_cost)),
        ("Selling price per product", money(result.selling_price)),
        ("Money left per product", money(result.contribution_margin)),
        ("Monthly expected sales", f"{result.quantity:,.0f} items"),
        ("Monthly revenue", money(result.total_revenue)),
        ("Monthly variable expenses", money(result.total_variable_cost)),
        ("Monthly total expenses", money(result.total_cost)),
        ("Monthly profit / (loss)", money(result.profit)),
        (
            "Break-even sales quantity",
            f"{result.break_even_quantity:,} items" if result.break_even_quantity is not None else "Not possible",
        ),
        ("Break-even revenue", money(result.break_even_revenue)),
    ]
    st.dataframe(
        pd.DataFrame(rows, columns=["Bakery measure", "Value"]),
        hide_index=True,
        width="stretch",
    )
    st.button("↩️ Reset bakery example", on_click=reset_case_study)
    download_buttons(result, "case_study")


def maths_page(result: FinancialResult) -> None:
    page_title(
        "Mathematical analysis",
        "The mathematics behind the calculator",
        "Break-even analysis studies where two linear functions meet: revenue and total cost.",
    )
    validation_message(result)

    st.subheader("1. Define the variable")
    st.write("Let $x$ be the number of items sold in one month.")
    st.latex(r"F=\text{fixed costs},\qquad p=\text{selling price per item},\qquad v=\text{variable cost per item}")

    st.subheader("2. Cost, revenue, and profit functions")
    cols = st.columns(3)
    with cols[0]:
        friendly_card("🧾", "Total cost function", "Fixed costs plus the cost of producing x items.")
        st.latex(r"C(x)=F+vx")
    with cols[1]:
        friendly_card("💰", "Revenue function", "Selling price multiplied by the number of items sold.")
        st.latex(r"R(x)=px")
    with cols[2]:
        friendly_card("📈", "Profit function", "Revenue minus total cost. Positive means profit; negative means loss.")
        st.latex(r"P(x)=R(x)-C(x)=(p-v)x-F")

    st.subheader("3. Contribution margin")
    st.write(
        "The contribution margin is the money each sale contributes towards paying fixed costs:"
    )
    st.latex(r"m=p-v")
    st.write(
        f"With the current numbers, $m = {result.selling_price:,.0f} - {result.variable_cost:,.0f} "
        f"= {result.contribution_margin:,.0f}$ rupees per item."
    )

    st.subheader("4. Solve for break-even")
    st.write("Break-even occurs when profit is zero, or equivalently when revenue equals total cost:")
    st.latex(r"P(x)=0 \iff R(x)=C(x) \iff px=F+vx \iff (p-v)x=F")
    st.latex(r"x^*=\frac{F}{p-v}\qquad (p>v)")

    if result.is_valid_break_even and result.break_even_quantity_exact is not None:
        st.success("Live substitution using the current calculator values:")
        st.latex(
            rf"x^*=\frac{{{result.fixed_costs:,.0f}}}"
            rf"{{{result.selling_price:,.0f}-{result.variable_cost:,.0f}}}"
            rf"=\frac{{{result.fixed_costs:,.0f}}}{{{result.contribution_margin:,.0f}}}"
            rf"\approx {result.break_even_quantity_exact:,.2f}\text{{ items}}"
        )
        st.write(
            f"Because a business cannot sell a fraction of an item in this example, we round **up** "
            f"to **{result.break_even_quantity:,} items**. Break-even revenue is approximately "
            f"$R(x^*) = {result.break_even_revenue:,.0f}$ rupees."
        )
    else:
        st.error(
            "There is no positive break-even solution when $p \\leq v$, because the denominator "
            "$p-v$ is zero or negative and each sale does not contribute towards fixed costs."
        )

    st.subheader("5. Graphical interpretation")
    st.markdown(
        """
        - The cost line $C(x)$ starts at fixed costs $F$ when $x=0$ and rises with slope $v$.
        - The revenue line $R(x)$ starts at the origin and rises with slope $p$.
        - If $p>v$, revenue rises faster, so the two lines cross exactly once.
        - Left of the crossing, $C(x)>R(x)$ and the business makes a loss.
        - Right of the crossing, $R(x)>C(x)$ and the business makes a profit.
        """
    )

    st.subheader("6. A Real Analysis viewpoint")
    st.markdown(
        """
        The profit function $P(x)=(p-v)x-F$ is a continuous linear function. When $p>v$, its slope
        $P'(x)=p-v$ is positive, so profit is strictly increasing and crosses zero exactly once.
        That unique root is the break-even quantity. This is why the graphical intersection and the
        algebraic solution always agree in this model.
        """
    )

    st.subheader("7. Assumptions and limitations")
    st.markdown(
        """
        This model assumes a constant selling price, constant variable cost per item, unchanged fixed
        costs, and that every item produced is sold. Real businesses may face discounts, waste,
        seasonal demand, taxes, and costs that change at higher production levels.
        """
    )


def sensitivity_table(result: FinancialResult) -> pd.DataFrame:
    scenarios = [
        ("Current numbers", result.fixed_costs, result.selling_price, result.variable_cost, result.quantity),
        ("Selling price +10%", result.fixed_costs, result.selling_price * 1.10, result.variable_cost, result.quantity),
        ("Selling price −10%", result.fixed_costs, result.selling_price * 0.90, result.variable_cost, result.quantity),
        ("Variable cost +10%", result.fixed_costs, result.selling_price, result.variable_cost * 1.10, result.quantity),
        ("Variable cost −10%", result.fixed_costs, result.selling_price, result.variable_cost * 0.90, result.quantity),
        ("Fixed costs +10%", result.fixed_costs * 1.10, result.selling_price, result.variable_cost, result.quantity),
        ("Fixed costs −10%", result.fixed_costs * 0.90, result.selling_price, result.variable_cost, result.quantity),
        ("Sales quantity +10%", result.fixed_costs, result.selling_price, result.variable_cost, result.quantity * 1.10),
        ("Sales quantity −10%", result.fixed_costs, result.selling_price, result.variable_cost, result.quantity * 0.90),
    ]

    rows = []
    for name, fixed, price, variable, quantity in scenarios:
        scenario = calculate_financials(fixed, price, variable, quantity)
        rows.append(
            {
                "Scenario": name,
                "Break-even items": f"{scenario.break_even_quantity:,}" if scenario.break_even_quantity else "Not possible",
                "Monthly profit / (loss)": money(scenario.profit),
                "Change from current profit": money(scenario.profit - result.profit),
            }
        )
    return pd.DataFrame(rows)


def insights_page(result: FinancialResult) -> None:
    page_title(
        "Insights & recommendations",
        "What the numbers are telling us",
        "These observations are generated automatically from the current calculator values.",
    )
    valid = validation_message(result)
    verdict_card(result)

    if not valid or result.break_even_quantity_exact is None:
        st.markdown(
            """
            ### Recommended first actions
            1. Raise the selling price above the variable cost per item.
            2. Reduce ingredient, packaging, or purchasing costs.
            3. Recheck the numbers before worrying about fixed costs or sales volume.
            """
        )
        return

    if result.profit >= 0:
        st.success(
            f"✅ The business is profitable at expected sales, earning **{money(result.profit)}** per month "
            f"with a profit margin of **{percent(result.profit_margin)}**."
        )
        cushion = result.quantity - result.break_even_quantity_exact
        st.write(
            f"Sales could fall by about **{cushion:,.0f} items** before profit reaches zero. "
            f"That is a margin of safety of **{percent(result.margin_of_safety_percent)}**."
        )
    else:
        missing = math.ceil(result.break_even_quantity_exact - result.quantity)
        st.warning(
            f"⚠️ The business is not yet profitable. It needs about **{missing:,} additional items** "
            f"per month to reach break-even."
        )

    price_up = calculate_financials(
        result.fixed_costs, result.selling_price * 1.10, result.variable_cost, result.quantity
    )
    variable_down = calculate_financials(
        result.fixed_costs, result.selling_price, result.variable_cost * 0.90, result.quantity
    )
    fixed_up = calculate_financials(
        result.fixed_costs * 1.10, result.selling_price, result.variable_cost, result.quantity
    )

    cards = [
        (
            "🏷️",
            "If price rises by 10%",
            f"Break-even falls to {price_up.break_even_quantity:,} items and monthly profit becomes {money(price_up.profit)}, "
            "assuming customers still buy the same quantity.",
        ),
        (
            "🧾",
            "If item cost falls by 10%",
            f"Break-even falls to {variable_down.break_even_quantity:,} items and monthly profit becomes {money(variable_down.profit)}.",
        ),
        (
            "🏠",
            "If fixed costs rise by 10%",
            f"Break-even rises to {fixed_up.break_even_quantity:,} items, showing why rent and salary increases need a sales plan.",
        ),
    ]
    cols = st.columns(3)
    for col, (icon, title, text) in zip(cols, cards):
        with col:
            friendly_card(icon, title, text)

    st.subheader("Sensitivity table: what changes, and by how much?")
    st.dataframe(sensitivity_table(result), hide_index=True, width="stretch")
    st.caption("Each row changes only one input by 10%, so the effect of that input is easy to compare.")

    st.subheader("Practical recommendations")
    st.markdown(
        """
        1. **Protect the contribution margin:** negotiate supplier prices and reduce waste before discounting.
        2. **Watch fixed costs:** every new monthly commitment raises the number of items that must be sold.
        3. **Test prices carefully:** a higher price lowers break-even mathematically, but may reduce customer demand.
        4. **Track actual sales weekly:** compare real sales with the break-even target, not only with last month.
        5. **Keep a safety cushion:** aiming exactly at break-even leaves no room for a slow week.
        """
    )
    download_buttons(result, "insights")


def about_page() -> None:
    page_title(
        "About project",
        "Small Business Break-Even & Profit Analysis",
        "A Real Analysis academic project by Adeela Rubab, connecting linear functions with everyday business decisions.",
    )

    cols = st.columns(3)
    with cols[0]:
        friendly_card("🎓", "Academic purpose", "To show how cost, revenue, and profit functions explain a real financial decision.")
    with cols[1]:
        friendly_card("🧮", "Interactive learning", "Change one number and immediately see the dashboard, charts, mathematics, and insights respond.")
    with cols[2]:
        friendly_card("🏪", "Small-business focus", "Designed around simple monthly numbers that a bakery, café, or clothing store can understand.")

    st.subheader("What the project demonstrates")
    st.markdown(
        """
        - Fixed and variable cost analysis
        - Contribution margin and break-even quantity
        - Revenue, total cost, profit, and loss calculations
        - Graphical interpretation of intersecting linear functions
        - Sensitivity analysis for price, cost, fixed expenses, and sales volume
        - Clear communication of mathematics through a user-friendly dashboard
        """
    )

    st.subheader("Data note")
    st.info(
        "All sample businesses and figures in this app are hypothetical and illustrative. "
        "They are intended for academic demonstration, not financial advice for a real business."
    )

    st.subheader("Technology")
    st.write(
        "Built with Python and Streamlit. Financial calculations are kept in a separate `finance.py` module, "
        "while Plotly provides the interactive charts."
    )


# ---------------------------------------------------------------------------
# App shell
# ---------------------------------------------------------------------------


def sidebar(result: FinancialResult) -> str:
    with st.sidebar:
        st.markdown("## 📈 Break-Even Lab")
        st.caption("Small Business Break-Even & Profit Analysis")
        st.radio("Choose a section", PAGES, key="page")
        st.divider()
        st.markdown("### Current snapshot")
        st.metric("Break-even items", f"{result.break_even_quantity:,}" if result.break_even_quantity else "—")
        st.metric("Monthly profit", money(result.profit))
        st.caption("Change numbers in the Calculator. Every section updates automatically.")
        st.divider()
        st.caption("Real Analysis academic project · Illustrative sample data")
    return st.session_state.page


def main() -> None:
    st.set_page_config(
        page_title="Small Business Break-Even & Profit Analysis",
        page_icon="📈",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    initialise_state()
    inject_css()

    result = current_result()
    page = sidebar(result)

    if page == PAGES[0]:
        home_page(result)
    elif page == PAGES[1]:
        calculator_page(result)
    elif page == PAGES[2]:
        dashboard_page(result)
    elif page == PAGES[3]:
        charts_page(result)
    elif page == PAGES[4]:
        case_study_page()
    elif page == PAGES[5]:
        maths_page(result)
    elif page == PAGES[6]:
        insights_page(result)
    else:
        about_page()

    st.markdown(
        '<div class="footer-note">Small Business Break-Even & Profit Analysis · Real Analysis Project · '
        'Sample data is hypothetical and illustrative.</div>',
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
