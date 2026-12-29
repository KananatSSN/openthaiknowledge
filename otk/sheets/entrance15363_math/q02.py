"""ข้อ 2 — the sine rule gives sin B = 3/4, and sin 3B = 3 sin B − 4 sin³B is the same for both possible B.

``check`` finds B itself, sharp and blunt."""
from math import asin, pi, sin

PARAMS = {'a': 2, 'b': 3}
ANSWER = 2.25
VARIANTS = [{'a': 3, 'b': 4}, {'a': 5, 'b': 6}]


def solve(a=2, b=3):
    s = b / (2 * a)
    return 12 * s - 16 * s ** 3


def check(a=2, b=3):
    sharp = asin(b * sin(pi / 6) / a)
    first, second = (4 * sin(3 * t) for t in (sharp, pi - sharp))
    assert abs(first - second) < 1e-9
    return first
