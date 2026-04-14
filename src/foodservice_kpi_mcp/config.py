from __future__ import annotations

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    transport: str = "stdio"


def get_settings() -> Settings:
    return Settings(
        transport=os.getenv("FOODSERVICE_KPI_MCP_TRANSPORT", "stdio"),
    )
