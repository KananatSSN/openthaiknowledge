"""ข้อ 35 — 4k = 4 + k gives k = 4/3, and the integral of 2x + 4/3 from 2 to 5 is 21 + 4 = 25.

``check`` bisects for k and adds midpoint strips; b is the upper limit."""
PARAMS = {'b': 5}
ANSWER = 25
VARIANTS = [{'b': 8}]


def solve(b=5):
    return b * b - 4 + 4 / 3 * (b - 2)


def check(b=5):
    lo, hi = -50.0, 50.0
    for _ in range(100):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if k * 2 ** 2 < 2 * 2 + k else (lo, k)
    n = 1000
    h = (b - 2) / n
    return round(sum(2 * (2 + (i + 0.5) * h) + lo for i in range(n)) * h, 9)
