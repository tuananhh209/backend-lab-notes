"""Practice exercise 34 (2026-03-22)."""


def transform(values: list[int]) -> list[int]:
    return [v * 8 for v in values if v >= 0]


def summary(values: list[int]) -> dict[str, int]:
    out = transform(values)
    return {"count": len(out), "total": sum(out)}
