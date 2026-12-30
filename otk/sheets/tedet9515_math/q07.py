"""ข้อ 7 — a = 3 and b = √6 − 2: 3x² + 5x − 2 = 0. The answer is the option number.

``check`` puts the options into the equation; order lists them."""
from math import floor, sqrt

PARAMS = {'order': ((-2, 1, 3), (2, 1, 3), (-3, 3, 2), (3, 3, 2), (-3, 2, 3))}
ANSWER = 1
VARIANTS = [{'order': ((2, 1, 3), (-3, 3, 2), (-2, 1, 3), (3, 3, 2), (-3, 2, 3))}]


def solve(order=((-2, 1, 3), (2, 1, 3), (-3, 3, 2), (3, 3, 2), (-3, 2, 3))):
    return order.index((-2, 1, 3)) + 1


def check(order=((-2, 1, 3), (2, 1, 3), (-3, 3, 2), (3, 3, 2), (-3, 2, 3))):
    s = sqrt(6)
    a = floor(1 + s)
    b = 1 + s - a
    ok = [k for k, (u, v, w) in enumerate(order, 1) if all(abs(a * x * x + (a - b + s) * x - (a - 1 + s) * b) < 1e-9 for x in (u, v / w))]
    return ok[0] if len(ok) == 1 else None

