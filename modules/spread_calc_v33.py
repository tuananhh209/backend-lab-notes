"""Module spread_calc (revision 33) for backend-lab-notes."""


def apply_spread(mid_rate: float, spread_bps: float) -> float:
    if mid_rate <= 0: raise ValueError('rate > 0')
    return round(mid_rate * (1.0 - spread_bps / 10000.0), 6)
