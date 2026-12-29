"""ข้อ 11 — the circle has centre (5, 0) and r = 3; the steepest line through 0 has slope 3/4.

``check`` halves for the last slope that meets the circle."""
PARAMS = {'c': 16}
ANSWER = 0.75
TOL = 1e-6
VARIANTS = [{'c': 9}, {'c': 21}]


def solve(c=16):
    return ((25 - c) / c) ** 0.5


def check(c=16):
    lo, hi = 0.0, 100.0
    for _ in range(200):
        m = (lo + hi) / 2
        # (1 + m²)x² − 10x + c = 0 has a root when its least value is not above 0
        x = 5 / (1 + m * m)
        lo, hi = (m, hi) if (1 + m * m) * x * x - 10 * x + c <= 0 else (lo, m)
    return lo
