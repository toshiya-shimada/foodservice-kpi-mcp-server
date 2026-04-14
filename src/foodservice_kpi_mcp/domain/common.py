from __future__ import annotations


def ensure_positive(value: float, field_name: str) -> None:
    if value <= 0:
        raise ValueError(f"{field_name} must be greater than 0.")


def ensure_non_negative(value: float, field_name: str) -> None:
    if value < 0:
        raise ValueError(f"{field_name} must be non-negative.")


def ratio(numerator: float, denominator: float) -> float:
    ensure_positive(denominator, "denominator")
    return numerator / denominator
