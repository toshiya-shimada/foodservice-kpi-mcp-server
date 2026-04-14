from __future__ import annotations

from foodservice_kpi_mcp.domain.labor import simulate_labor_cost_ratio as simulate_labor_cost_ratio_domain


def simulate_labor_cost_ratio(
    hourly_wage: float,
    staff_count: float,
    shift_hours: float,
    expected_sales: float,
) -> dict[str, object]:
    return simulate_labor_cost_ratio_domain(
        hourly_wage=hourly_wage,
        staff_count=staff_count,
        shift_hours=shift_hours,
        expected_sales=expected_sales,
    )
