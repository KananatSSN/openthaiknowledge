"""ข้อ 16 — u · v = 2; 1 has v · w = −(2/5)(4 − 9) = 2 and length 2.

``check`` tests every option."""
from math import hypot, sqrt

PARAMS = {'u': (-1, -1)}
ANSWER = '1'
VARIANTS = [{'u': (-1, 1.4)}]
_O = ((-8 / 5, -6 / 5), (-8 / 5, 6 / 5), (10 / sqrt(26), 2 / sqrt(26)), (10 / sqrt(26), -2 / sqrt(26)))


def solve(u=(-1, -1)):
    k = u[0] - 3 * u[1]
    return ', '.join(str(i) for i, v in enumerate((2, -26 / 5, 4 / sqrt(26), 16 / sqrt(26)), 1) if abs(v - k) < 1e-9)


def check(u=(-1, -1)):
    v = (1, -3)
    return ', '.join(str(i) for i, w in enumerate(_O, 1)
                     if abs(hypot(*w) - 2) < 1e-9 and abs((w[0] - u[0]) * v[0] + (w[1] - u[1]) * v[1]) < 1e-9)
