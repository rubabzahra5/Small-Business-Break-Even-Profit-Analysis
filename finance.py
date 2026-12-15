"""Financial calculation logic for the Small Business Break-Even & Profit Analysis app.

This module is intentionally separate from the Streamlit UI so the mathematics
can be tested independently.
"""

from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class FinancialResult:
    fixed_costs: float
    selling_price: float
    variable_cost: float
    quantity: float
    contribution_margin: float
    contribution_margin_ratio: float | None
    break_even_quantity_exact: float | None
    break_even_quantity: int | None
    break_even_revenue: float | None
    total_revenue: float
    total_variable_cost: float
    total_cost: float
    profit: float
    profit_margin: float | None
    margin_of_safety_units: float | None
    margin_of_safety_percent: float | None
    is_valid_break_even: bool


def calculate_financials(
    fixed_costs: float,
    selling_price: float,
    variable_cost: float,
    quantity: float,
) -> FinancialResult:
    """Calculate break-even and profitability indicators.

    A break-even point exists in this linear model only when each sale makes a
    positive contribution: selling price must be greater than variable cost.
    """
    fixed_costs = float(fixed_costs)
    selling_price = float(selling_price)
    variable_cost = float(variable_cost)
    quantity = float(quantity)

    inputs = {
        "Fixed costs": fixed_costs,
        "Selling price": selling_price,
        "Variable cost": variable_cost,
        "Quantity": quantity,
    }
    for label, value in inputs.items():
        if not math.isfinite(value) or value < 0:
            raise ValueError(f"{label} cannot be negative — please enter 0 or more.")

    contribution_margin = selling_price - variable_cost
    total_revenue = selling_price * quantity
    total_variable_cost = variable_cost * quantity
    total_cost = fixed_costs + total_variable_cost
    profit = total_revenue - total_cost

    contribution_margin_ratio = (
        contribution_margin / selling_price if selling_price > 0 else None
    )
    profit_margin = profit / total_revenue if total_revenue > 0 else None

    if contribution_margin > 0:
        break_even_exact = fixed_costs / contribution_margin
        break_even_quantity = int(math.ceil(break_even_exact))
        break_even_revenue = break_even_exact * selling_price
        margin_of_safety_units = quantity - break_even_exact
        margin_of_safety_percent = (
            margin_of_safety_units / quantity if quantity > 0 else None
        )
        is_valid = True
    else:
        break_even_exact = None
        break_even_quantity = None
        break_even_revenue = None
        margin_of_safety_units = None
        margin_of_safety_percent = None
        is_valid = False

    return FinancialResult(
        fixed_costs=fixed_costs,
        selling_price=selling_price,
        variable_cost=variable_cost,
        quantity=quantity,
        contribution_margin=contribution_margin,
        contribution_margin_ratio=contribution_margin_ratio,
        break_even_quantity_exact=break_even_exact,
        break_even_quantity=break_even_quantity,
        break_even_revenue=break_even_revenue,
        total_revenue=total_revenue,
        total_variable_cost=total_variable_cost,
        total_cost=total_cost,
        profit=profit,
        profit_margin=profit_margin,
        margin_of_safety_units=margin_of_safety_units,
        margin_of_safety_percent=margin_of_safety_percent,
        is_valid_break_even=is_valid,
    )


def money(value: float | None) -> str:
    """Format a value as Pakistani rupees for display."""
    if value is None or not math.isfinite(value):
        return "—"
    sign = "-" if value < 0 else ""
    return f"{sign}Rs. {abs(value):,.0f}"


def percent(value: float | None) -> str:
    if value is None or not math.isfinite(value):
        return "—"
    return f"{value * 100:,.1f}%"
