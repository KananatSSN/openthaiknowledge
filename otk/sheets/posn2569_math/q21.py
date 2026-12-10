"""ข้อ 21 — G is the centre of ABCD; a circle of radius r tangent to two sides through G has 2(s/2 − r)² = r² with r < s/2, so
s = r(2 + √2) = 2√2 for r = 2(√2 − 1), and the area is 8.

Generalised to r = q(√2 − 1), area 2q². ``check`` bisects for s."""

PARAMS = {'q': 2}
ANSWER = 8
VARIANTS = [{'q': 3}, {'q': 1}, {'q': 5}]
TOL = 1e-9


def solve(q=2):
    return 2 * q * q


def check(q=2):
    import math
    r = q * (math.sqrt(2) - 1)
    g = lambda s: math.dist((r, r), (s / 2, s / 2)) - r
    lo, hi = 2 * r, 100.0 * r
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if g(m) > 0 else (m, hi)
    v = lo * lo
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
