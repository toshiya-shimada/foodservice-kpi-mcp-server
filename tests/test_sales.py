from __future__ import annotations

import pytest

from foodservice_kpi_mcp.domain.sales import simulate_sales_from_basic_assumptions


def test_simulate_sales_from_basic_assumptions() -> None:
    result = simulate_sales_from_basic_assumptions(
        customer_count=50,
        average_spend_per_customer=1200,
        operating_days=26,
    )
    assert result["estimated_sales"] == pytest.approx(1560000)
