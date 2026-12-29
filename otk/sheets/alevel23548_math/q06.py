"""ข้อ 6 — (f + g)(t) = 2t + 8 and f(2) = 2, so 2h(2) + 8 = 2 and h(2) = −3.

``check`` scans quarters for h(x); the variant changes x."""
from fractions import Fraction

PARAMS = {'x': 2}
ANSWER = -3
VARIANTS = [{'x': 1}]


def solve(x=2):
    return (-x + 4 - 8) / 2


def check(x=2):
    found = [t for t in (Fraction(k, 4) for k in range(-200, 201)) if (-t + 4) + (3 * t + 4) == -x + 4]
    assert len(found) == 1
    return float(found[0])
