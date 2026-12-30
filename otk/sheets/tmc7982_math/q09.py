"""ข้อ 9 — (3) reads v · (u + v) = 2|v|² = 1, and |u + v|² = 2 gives |u|² = 1/2: 10 + 5 = 15.

``check`` finds v on the line (3) by bisection; k is the right side of (3)."""
PARAMS = {'k': 1}
ANSWER = 15
VARIANTS = [{'k': 0.5}]


def solve(k=1):
    v2 = k / 2
    return 20 * (2 - 3 * v2) + 20 * v2 * v2


def check(k=1):
    # v = (p, p − k), u = (1 − p, −1 − p + k)
    def gap(p):
        return (1 - p) * p + (k - 1 - p) * (p - k) - p * p - (p - k) ** 2
    lo, hi = k / 2, 5.0
    for _ in range(200):
        p = (lo + hi) / 2
        lo, hi = (p, hi) if gap(p) > 0 else (lo, p)
    return round(20 * ((1 - lo) ** 2 + (k - 1 - lo) ** 2) + 20 * (lo * lo + (lo - k) ** 2) ** 2, 6)
