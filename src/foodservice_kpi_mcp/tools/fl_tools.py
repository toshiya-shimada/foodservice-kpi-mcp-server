from __future__ import annotations

from foodservice_kpi_mcp.domain.fl import (
    calculate_flaro_ratio as calculate_flaro_ratio_domain,
    calculate_fl_ratio as calculate_fl_ratio_domain,
    calculate_flr_ratio as calculate_flr_ratio_domain,
)


def calculate_fl_ratio(sales: float, food_cost: float, labor_cost: float) -> dict[str, object]:
    return calculate_fl_ratio_domain(sales=sales, food_cost=food_cost, labor_cost=labor_cost)


def calculate_flr_ratio(
    sales: float,
    food_cost: float,
    labor_cost: float,
    rent_cost: float,
) -> dict[str, object]:
    return calculate_flr_ratio_domain(
        sales=sales,
        food_cost=food_cost,
        labor_cost=labor_cost,
        rent_cost=rent_cost,
    )


def calculate_flaro_ratio(
    sales: float,
    food_cost: float,
    labor_cost: float,
    rent_cost: float,
    other_operating_cost: float,
) -> dict[str, object]:
    return calculate_flaro_ratio_domain(
        sales=sales,
        food_cost=food_cost,
        labor_cost=labor_cost,
        rent_cost=rent_cost,
        other_operating_cost=other_operating_cost,
    )
