"""ข้อ 13 — (y − 1)²/9 − (x − 2)²/16 = 1: foci (2, 6), (2, −4); V(−1, 2): 10 + 5 + 3√5.

``check`` finds c from the constant difference of distances."""
from math import hypot, sqrt

PARAMS = {'vx': -1}
ANSWER = 15 + 3 * sqrt(5)
VARIANTS = [{'vx': 3}]


def solve(vx=-1):
    return 10 + hypot(vx - 2, 4) + hypot(vx - 2, 6)


def check(vx=-1):
    P = [(2 + u, 1 + 3 * sqrt(1 + u * u / 16)) for u in (1, 4, 9)]
    c = next(k / 10 for k in range(31, 200)
             if all(abs(abs(hypot(x - 2, y - 1 - k / 10) - hypot(x - 2, y - 1 + k / 10)) - 6) < 1e-9 for x, y in P))
    return 2 * c + hypot(vx - 2, 2 - 1 - c) + hypot(vx - 2, 2 - 1 + c)
