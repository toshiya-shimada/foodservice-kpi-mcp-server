from __future__ import annotations

from foodservice_kpi_mcp.domain.pl import generate_simple_pl as generate_simple_pl_domain


def generate_simple_pl(
    sales: float,
    food_cost: float,
    labor_cost: float,
    rent_cost: float,
    other_operating_cost: float,
) -> dict[str, object]:
    return generate_simple_pl_domain(
        sales=sales,
        food_cost=food_cost,
        labor_cost=labor_cost,
        rent_cost=rent_cost,
        other_operating_cost=other_operating_cost,
    )
