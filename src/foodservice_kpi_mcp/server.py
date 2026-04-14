from __future__ import annotations

from foodservice_kpi_mcp.config import get_settings
from foodservice_kpi_mcp.tools.break_even_tools import calculate_break_even_sales
from foodservice_kpi_mcp.tools.fl_tools import (
    calculate_flaro_ratio,
    calculate_fl_ratio,
    calculate_flr_ratio,
)
from foodservice_kpi_mcp.tools.labor_tools import simulate_labor_cost_ratio
from foodservice_kpi_mcp.tools.pl_tools import generate_simple_pl
from foodservice_kpi_mcp.tools.sales_tools import simulate_sales_from_basic_assumptions


def create_server():
    from mcp.server.fastmcp import FastMCP

    server = FastMCP("foodservice-kpi-mcp-server")
    server.tool()(calculate_fl_ratio)
    server.tool()(calculate_flr_ratio)
    server.tool()(calculate_flaro_ratio)
    server.tool()(calculate_break_even_sales)
    server.tool()(simulate_labor_cost_ratio)
    server.tool()(simulate_sales_from_basic_assumptions)
    server.tool()(generate_simple_pl)
    return server


def main() -> None:
    settings = get_settings()
    server = create_server()
    if settings.transport != "stdio":
        raise ValueError("Only stdio transport is supported in v0.1.")
    server.run()
