from __future__ import annotations

import pytest

from foodservice_kpi_mcp.domain.pl import generate_simple_pl


def test_generate_simple_pl() -> None:
    result = generate_simple_pl(
        sales=1000,
        food_cost=300,
        labor_cost=250,
        rent_cost=100,
        other_operating_cost=150,
    )
    assert result["gross_profit"] == pytest.approx(700)
    assert result["operating_profit"] == pytest.approx(200)
    assert result["operating_margin_ratio"] == pytest.approx(0.2)
