from __future__ import annotations

from typing import TypedDict


class RatioOutput(TypedDict, total=False):
    summary: str
    warnings: list[str]


class SalesOutput(TypedDict):
    estimated_sales: float
    assumption_summary: str
    warnings: list[str]
