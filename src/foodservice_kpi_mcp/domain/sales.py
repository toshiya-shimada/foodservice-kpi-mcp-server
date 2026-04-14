from __future__ import annotations

from foodservice_kpi_mcp.domain.common import ensure_non_negative


def simulate_sales_from_basic_assumptions(
    customer_count: float,
    average_spend_per_customer: float,
    operating_days: float,
) -> dict[str, object]:
    ensure_non_negative(customer_count, "customer_count")
    ensure_non_negative(average_spend_per_customer, "average_spend_per_customer")
    ensure_non_negative(operating_days, "operating_days")

    estimated_sales = customer_count * average_spend_per_customer * operating_days

    return {
        "estimated_sales": estimated_sales,
        "assumption_summary": (
            f"Assumes {customer_count:g} customers, average spend {average_spend_per_customer:.2f}, and {operating_days:g} operating days."
        ),
        "warnings": [],
    }
