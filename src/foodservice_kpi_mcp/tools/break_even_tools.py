from __future__ import annotations

from foodservice_kpi_mcp.domain.break_even import calculate_break_even_sales as calculate_break_even_sales_domain


def calculate_break_even_sales(fixed_costs: float, variable_cost_ratio: float) -> dict[str, object]:
    return calculate_break_even_sales_domain(
        fixed_costs=fixed_costs,
        variable_cost_ratio=variable_cost_ratio,
    )
