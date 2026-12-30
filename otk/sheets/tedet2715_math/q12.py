"""ข้อ 12 — 36 by 24: the common divisors 1, 2, 3, 4, 6, 12.

``check`` tries the sides of the squares; d is the difference of the sides."""
from math import gcd

PARAMS = {'d': 12}
ANSWER = 6
VARIANTS = [{'d': 24}]


def solve(d=12):
    long, wide = (60 + d) // 2, (60 - d) // 2
    g = gcd(long, wide)
    return sum(g % k == 0 for k in range(1, g + 1))


def check(d=12):
    wide = next(w for w in range(1, 60) if 2 * w + 2 * (w + d) == 120)
    return sum(wide % s == 0 and (wide + d) % s == 0 for s in range(1, wide + 1))

