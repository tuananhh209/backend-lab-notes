"""Module retry_window (revision 33) for backend-lab-notes."""


def next_backoff(attempt: int, base: float = 1.5, max_wait: float = 60.0) -> float:
    if attempt < 1: raise ValueError('attempt >= 1')
    return min(max_wait, round(base * (2 ** (attempt - 1)), 2))
