"""ข้อ 22 — L touches at (1, 3): y = 2x + 1, nearest the origin at (−2/5, 1/5).

``check`` finds the constant of L by touching and the point by a search."""
PARAMS = {'c': 2}
ANSWER = -0.2
VARIANTS = [{'c': 7}]
TOL = 1e-6


def solve(c=2):
    return -(c - 1) / 5


def check(c=2):
    k = min(x * x + c - 2 * x for x in (j / 100 for j in range(-500, 501)))
    lo, hi = -100.0, 100.0
    for _ in range(200):
        p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, q) if p * p + (2 * p + k) ** 2 < q * q + (2 * q + k) ** 2 else (p, hi)
    return lo + 2 * lo + k
