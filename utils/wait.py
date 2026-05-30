from __future__ import annotations


def seconds(value: int | float) -> int:
    return int(float(value) * 1000)
