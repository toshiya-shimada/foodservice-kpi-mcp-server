from __future__ import annotations

import pytest

from foodservice_kpi_mcp.domain.labor import simulate_labor_cost_ratio


def test_simulate_labor_cost_ratio() -> None:
    result = simulate_labor_cost_ratio(
        hourly_wage=1200,
        staff_count=3,
        shift_hours=8,
        expected_sales=50000,
    )
    assert result["total_labor_cost"] == pytest.approx(28800)
    assert result["labor_cost_ratio"] == pytest.approx(0.576)
