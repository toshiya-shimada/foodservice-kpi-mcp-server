from __future__ import annotations

from foodservice_kpi_mcp.domain.common import ensure_non_negative


def calculate_break_even_sales(fixed_costs: float, variable_cost_ratio: float) -> dict[str, object]:
    ensure_non_negative(fixed_costs, "fixed_costs")
    if not 0 <= variable_cost_ratio < 1:
        raise ValueError("variable_cost_ratio must be between 0 and 1, excluding 1.")

    contribution_margin_ratio = 1 - variable_cost_ratio
    break_even_sales = fixed_costs / contribution_margin_ratio

    return {
        "break_even_sales": break_even_sales,
        "contribution_margin_ratio": contribution_margin_ratio,
        "summary": f"Break-even sales are {break_even_sales:.2f}.",
        "warnings": [],
    }
