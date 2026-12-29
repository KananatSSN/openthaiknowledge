"""ข้อ 61 — The terms tend to 2 · 1/4 = 0.5, and so do their means.

``check`` averages a long stretch; c is the constant 1/4."""
PARAMS = {'c': 0.25}
ANSWER = 0.5
VARIANTS = [{'c': 0.4}]
TOL = 1e-4


def solve(c=0.25):
    return 2 * c


def check(c=0.25):
    n = 200000
    return sum(2 * (0.5 ** min(k, 1000) + c) for k in range(1, n + 1)) / n
