"""ข้อ 4 — O is the middle of FF′, the hypotenuse, so OP = OF = c = 3.

``check`` finds b from the right angle."""
from math import hypot

PARAMS = {'p': 5, 'q': 4, 'x': -2}      # px² − qy² = pq
ANSWER = 3
VARIANTS = [{'p': 12}, {'p': 16, 'q': 9}]


def solve(p=5, q=4, x=-2):
    return (p + q) ** 0.5


def check(p=5, q=4, x=-2):
    y = 1.0                             # a point far out gives the slope; the focus by distances
    a = q ** 0.5
    X = (q * (1 + y * y / p)) ** 0.5
    lo, hi = a, 100.0
    for _ in range(200):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if hypot(X + c, y) - hypot(X - c, y) < 2 * a else (lo, c)
    b = ((lo - x) * (lo + x)) ** 0.5    # (c − x)(c + x) = b²
    return round(hypot(x, b), 6)
