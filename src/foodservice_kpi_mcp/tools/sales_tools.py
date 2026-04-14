from __future__ import annotations

from foodservice_kpi_mcp.domain.sales import (
    simulate_sales_from_basic_assumptions as simulate_sales_from_basic_assumptions_domain,
)


def simulate_sales_from_basic_assumptions(
    customer_count: float,
    average_spend_per_customer: float,
    operating_days: float,
) -> dict[str, object]:
    return simulate_sales_from_basic_assumptions_domain(
        customer_count=customer_count,
        average_spend_per_customer=average_spend_per_customer,
        operating_days=operating_days,
    )
