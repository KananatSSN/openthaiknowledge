"""ข้อ 60 — log x = (2/n³) log y, so 2/n³ = 81 and n³ = 2/81.

``check`` measures the slope for the exponent found."""
from math import log10

PARAMS = {'m': 81}
ANSWER = 2 / 81
VARIANTS = [{'m': 16}]


def solve(m=81):
    return 2 / m


def check(m=81):
    def slope(e):
        (x1, y1), (x2, y2) = [(x, (x ** e) ** 0.5) for x in (2, 5)]
        return (log10(x2) - log10(x1)) / (log10(y2) - log10(y1))
    lo, hi = 1e-3, 10.0
    for _ in range(100):
        e = (lo + hi) / 2
        lo, hi = (e, hi) if slope(e) > m else (lo, e)
    return lo
