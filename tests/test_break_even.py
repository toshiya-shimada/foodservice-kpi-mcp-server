from __future__ import annotations

import pytest

from foodservice_kpi_mcp.domain.break_even import calculate_break_even_sales


def test_calculate_break_even_sales() -> None:
    result = calculate_break_even_sales(fixed_costs=300, variable_cost_ratio=0.4)
    assert result["contribution_margin_ratio"] == pytest.approx(0.6)
    assert result["break_even_sales"] == pytest.approx(500)


def test_calculate_break_even_sales_rejects_invalid_ratio() -> None:
    with pytest.raises(ValueError):
        calculate_break_even_sales(fixed_costs=300, variable_cost_ratio=1.0)
