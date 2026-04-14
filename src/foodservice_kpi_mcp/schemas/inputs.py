from __future__ import annotations

from typing import TypedDict


class FlRatioInput(TypedDict):
    sales: float
    food_cost: float
    labor_cost: float


class FlrRatioInput(FlRatioInput):
    rent_cost: float


class FlaroRatioInput(FlrRatioInput):
    other_operating_cost: float


class BreakEvenInput(TypedDict):
    fixed_costs: float
    variable_cost_ratio: float


class LaborSimulationInput(TypedDict):
    hourly_wage: float
    staff_count: float
    shift_hours: float
    expected_sales: float


class SalesSimulationInput(TypedDict):
    customer_count: float
    average_spend_per_customer: float
    operating_days: float


class SimplePlInput(TypedDict):
    sales: float
    food_cost: float
    labor_cost: float
    rent_cost: float
    other_operating_cost: float
