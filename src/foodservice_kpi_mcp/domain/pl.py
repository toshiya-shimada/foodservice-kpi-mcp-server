from __future__ import annotations

from foodservice_kpi_mcp.domain.common import ensure_non_negative, ensure_positive, ratio


def generate_simple_pl(
    sales: float,
    food_cost: float,
    labor_cost: float,
    rent_cost: float,
    other_operating_cost: float,
) -> dict[str, object]:
    ensure_positive(sales, "sales")
    ensure_non_negative(food_cost, "food_cost")
    ensure_non_negative(labor_cost, "labor_cost")
    ensure_non_negative(rent_cost, "rent_cost")
    ensure_non_negative(other_operating_cost, "other_operating_cost")

    gross_profit = sales - food_cost
    operating_profit = sales - food_cost - labor_cost - rent_cost - other_operating_cost

    return {
        "sales": sales,
        "gross_profit": gross_profit,
        "gross_margin_ratio": ratio(gross_profit, sales),
        "operating_profit": operating_profit,
        "operating_margin_ratio": ratio(operating_profit, sales),
        "ratio_summary": {
            "food_cost_ratio": ratio(food_cost, sales),
            "labor_cost_ratio": ratio(labor_cost, sales),
            "rent_cost_ratio": ratio(rent_cost, sales),
            "other_operating_cost_ratio": ratio(other_operating_cost, sales),
        },
        "summary": f"Gross profit is {gross_profit:.2f} and operating profit is {operating_profit:.2f}.",
        "warnings": [],
    }
