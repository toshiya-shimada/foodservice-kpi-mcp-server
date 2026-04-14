from __future__ import annotations

from foodservice_kpi_mcp.domain.common import ensure_non_negative, ensure_positive, ratio


def calculate_fl_ratio(sales: float, food_cost: float, labor_cost: float) -> dict[str, object]:
    ensure_positive(sales, "sales")
    ensure_non_negative(food_cost, "food_cost")
    ensure_non_negative(labor_cost, "labor_cost")

    total_fl_cost = food_cost + labor_cost
    fl_ratio = ratio(total_fl_cost, sales)
    food_cost_ratio = ratio(food_cost, sales)
    labor_cost_ratio = ratio(labor_cost, sales)

    return {
        "fl_ratio": fl_ratio,
        "food_cost_ratio": food_cost_ratio,
        "labor_cost_ratio": labor_cost_ratio,
        "total_fl_cost": total_fl_cost,
        "summary": f"FL ratio is {fl_ratio:.2%} with food cost {food_cost_ratio:.2%} and labor cost {labor_cost_ratio:.2%}.",
        "warnings": [],
    }


def calculate_flr_ratio(
    sales: float,
    food_cost: float,
    labor_cost: float,
    rent_cost: float,
) -> dict[str, object]:
    ensure_positive(sales, "sales")
    ensure_non_negative(food_cost, "food_cost")
    ensure_non_negative(labor_cost, "labor_cost")
    ensure_non_negative(rent_cost, "rent_cost")

    total_flr_cost = food_cost + labor_cost + rent_cost
    flr_ratio = ratio(total_flr_cost, sales)

    return {
        "flr_ratio": flr_ratio,
        "food_cost_ratio": ratio(food_cost, sales),
        "labor_cost_ratio": ratio(labor_cost, sales),
        "rent_cost_ratio": ratio(rent_cost, sales),
        "total_flr_cost": total_flr_cost,
        "summary": f"FLR ratio is {flr_ratio:.2%}.",
        "warnings": [],
    }


def calculate_flaro_ratio(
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

    total_operating_cost = food_cost + labor_cost + rent_cost + other_operating_cost
    flaro_ratio = ratio(total_operating_cost, sales)
    operating_margin = 1 - flaro_ratio

    return {
        "flaro_ratio": flaro_ratio,
        "food_cost_ratio": ratio(food_cost, sales),
        "labor_cost_ratio": ratio(labor_cost, sales),
        "rent_cost_ratio": ratio(rent_cost, sales),
        "other_operating_cost_ratio": ratio(other_operating_cost, sales),
        "total_operating_cost": total_operating_cost,
        "operating_margin_before_non_operating_items": operating_margin,
        "summary": f"FLARO ratio is {flaro_ratio:.2%} and operating margin before non-operating items is {operating_margin:.2%}.",
        "warnings": [],
    }
