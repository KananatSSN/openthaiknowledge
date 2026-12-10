"""ข้อ 44 — with p = 3ˣ and q = 3ʸ: p − q = 24 and pq(p + q) = 2430, so p = 27, q = 3: x = 3, y = 1 and x² + y² = 10.

The answer is x² + y². ``check`` bisects on q."""

PARAMS = {'diff': 24, 'val': 2430}
ANSWER = 10
VARIANTS = [{'diff': 78, 'val': 20412}, {'diff': 6, 'val': 324}, {'diff': 72, 'val': 65610}]
TOL = 1e-6


def solve(diff=24, val=2430):
    for y in range(-10, 30):
        for x in range(y, 30):
            if 3 ** x - 3 ** y == diff and 3 ** (2 * x + y) + 3 ** (x + 2 * y) == val:
                return x * x + y * y
    return None


def check(diff=24, val=2430):
    import math
    g = lambda q: q * (q + diff) * (2 * q + diff) - val
    lo, hi = 1e-9, 1e6
    for _ in range(300):
        m = (lo + hi) / 2
        if g(m) < 0:
            lo = m
        else:
            hi = m
    y = math.log(lo, 3)
    x = math.log(lo + diff, 3)
    v = x * x + y * y
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
