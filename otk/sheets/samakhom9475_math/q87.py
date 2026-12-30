"""ข้อ 87 — √(1 − x²) = x − 1 gives x = 0 or 1, and only x = 1 satisfies the equation.

``check`` counts sign changes and exact hits; c is the 1 in x − 1."""
from math import acos, asin

PARAMS = {'c': 1}
ANSWER = 1
VARIANTS = [{'c': 2}]


def solve(c=1):
    # 2x² − 2cx + c² − 1 = 0 with x − c ≥ 0
    disc = 4 * c * c - 8 * (c * c - 1)
    if disc < 0:
        return 0
    roots = {(2 * c + s * disc ** 0.5) / 4 for s in (1, -1)}
    return sum(c <= x <= 1 for x in roots)


def check(c=1):
    lo, hi = max(-1, c - 1), 1
    n, count, before = 4000, 0, None
    for k in range(n + 1):
        x = lo + (hi - lo) * k / n
        gap = asin(x) - acos(min(1, max(-1, x - c)))
        if abs(gap) < 1e-12 or (before is not None and before * gap < 0):
            count += 1
        before = gap if abs(gap) >= 1e-12 else None
    return count
