from __future__ import annotations

from foodservice_kpi_mcp.domain.common import ensure_non_negative, ensure_positive, ratio


def simulate_labor_cost_ratio(
    hourly_wage: float,
    staff_count: float,
    shift_hours: float,
    expected_sales: float,
) -> dict[str, object]:
    ensure_non_negative(hourly_wage, "hourly_wage")
    ensure_non_negative(staff_count, "staff_count")
    ensure_non_negative(shift_hours, "shift_hours")
    ensure_positive(expected_sales, "expected_sales")

    total_labor_cost = hourly_wage * staff_count * shift_hours
    labor_cost_ratio = ratio(total_labor_cost, expected_sales)

    return {
        "total_labor_cost": total_labor_cost,
        "labor_cost_ratio": labor_cost_ratio,
        "assumption_summary": (
            f"Assumes {staff_count:g} staff at {hourly_wage:.2f} per hour for {shift_hours:g} hours."
        ),
        "warnings": [],
    }
