from __future__ import annotations

import pytest

from foodservice_kpi_mcp.domain.fl import (
    calculate_flaro_ratio,
    calculate_fl_ratio,
    calculate_flr_ratio,
)


def test_calculate_fl_ratio() -> None:
    result = calculate_fl_ratio(sales=1000, food_cost=300, labor_cost=250)
    assert result["fl_ratio"] == pytest.approx(0.55)
    assert result["total_fl_cost"] == 550


def test_calculate_flr_ratio() -> None:
    result = calculate_flr_ratio(sales=1000, food_cost=300, labor_cost=250, rent_cost=100)
    assert result["flr_ratio"] == pytest.approx(0.65)
    assert result["rent_cost_ratio"] == pytest.approx(0.1)


def test_calculate_flaro_ratio() -> None:
    result = calculate_flaro_ratio(
        sales=1000,
        food_cost=300,
        labor_cost=250,
        rent_cost=100,
        other_operating_cost=150,
    )
    assert result["flaro_ratio"] == pytest.approx(0.8)
    assert result["operating_margin_before_non_operating_items"] == pytest.approx(0.2)
