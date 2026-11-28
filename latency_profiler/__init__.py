"""Percentiles and burst detection over request latency data."""

from __future__ import annotations

import json
from pathlib import Path

__version__ = "0.1.0"


def percentiles(values: list[float]) -> dict:
    if not values:
        return {}
    ordered = sorted(values)

    def at(p: float) -> float:
        return round(ordered[min(len(ordered) - 1, int(len(ordered) * p))], 4)

    return {
        "count": len(values),
        "mean": round(sum(values) / len(values), 4),
        "p50": at(0.5),
        "p90": at(0.9),
        "p95": at(0.95),
        "p99": at(0.99),
        "max": round(ordered[-1], 4),
    }


def bursts(values: list[float], threshold: float, run: int = 2) -> list[int]:
    """Indices where at least ``run`` consecutive samples exceed ``threshold``."""
    found = []
    streak = 0
    for index, value in enumerate(values):
        streak = streak + 1 if value > threshold else 0
        if streak >= run:
            found.append(index)
    return found


def from_log(path: str | Path) -> list[float]:
    return [
        float(json.loads(line)["latency"])
        for line in Path(path).read_text(encoding="utf-8").splitlines()
        if line.strip() and "latency" in line
    ]
