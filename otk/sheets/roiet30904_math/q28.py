"""ข้อ 28 — a square with the area of a 16 × 18 rectangle (288) has diagonal √(2 × 288) = 24.

The answer is the diagonal. ``check`` finds the side by bisection."""

PARAMS = {'w': 16, 'h': 18}
ANSWER = 24.0
VARIANTS = [{'w': 8, 'h': 4}, {'w': 25, 'h': 2}, {'w': 9, 'h': 4}]
TOL = 1e-9


def solve(w=16, h=18):
    return (2 * w * h) ** 0.5


def check(w=16, h=18):
    lo, hi = 0.0, float(w * h)
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m * m < w * h else (lo, m)
    return (2 * lo * lo) ** 0.5
