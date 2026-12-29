"""ข้อ 15 — the first needs a point of [−2, 4]; the second must avoid −3, 0 and 3; only (−3, 0) does both.

``check`` tests fine steps inside each interval."""
from fractions import Fraction as F

PARAMS = {'top': 8}
ANSWER = '2'
VARIANTS = [{'top': 100}]
_U = ((-3, -2), (-3, 0), (0, 4), (-2, 3))


def solve(top=8):
    r = (1 + top) ** 0.5
    return ', '.join(str(i) for i, (a, b) in enumerate(_U, 1)
                     if max(a, 1 - r) < min(b, 1 + r) and not any(a < z < b for z in (-3, 0, 3)))


def check(top=8):
    out = []
    for i, (a, b) in enumerate(_U, 1):
        xs = [a + F(k, 20) for k in range(1, 20 * (b - a))]
        if any(x * x - 2 * x <= top for x in xs) and all(x ** 3 - 9 * x != 0 for x in xs):
            out.append(str(i))
    return ', '.join(out)
