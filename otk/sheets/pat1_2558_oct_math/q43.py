"""ข้อ 43 — the logarithms give x = y, and √(2 − x) + √x = 2 is the greatest value of the left side, reached only at x = 1:
x² + y² = 2.

The first equation is √(s − x) + √y = r. ``check`` takes y from the second printed equation and works outwards from the top of
the first."""
import math

PARAMS = {'s': 2, 'r': 2}
ANSWER = 2
TOL = 1e-5
VARIANTS = [{'s': 5, 'r': 3}, {'s': 10, 'r': 4}, {'s': 13, 'r': 5}]


def solve(s, r):
    p = (r * r - s) / 2                                  # √x·√(s − x) = p
    x = (s + math.sqrt(s * s - 4 * p * p)) / 2
    return 2 * x * x


def check(s, r):
    y_of = lambda x: 2 ** (2 * (3 * math.log(16 * x * x, 4) - 6) / 6)
    left = lambda x: math.sqrt(s - x) + math.sqrt(y_of(x))
    lo, hi = 1e-9, float(s)
    for _ in range(100):
        p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, q) if left(p) > left(q) else (p, hi)
    top = (lo + hi) / 2
    if abs(left(top) - r) < 1e-9:
        return top ** 2 + y_of(top) ** 2
    lo, hi = top, float(s)                               # the larger root is to the right of the top
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if left(x) > r else (lo, x)
    return lo ** 2 + y_of(lo) ** 2
