"""ข้อ 8 — The other two add to 11 and their squares to 106 − 41 = 65: they are 4 and 7, which differ by 3.

``check`` tries whole numbers."""
from math import sqrt

PARAMS = {'var': 5.2}
ANSWER = 3
VARIANTS = [{'var': 6.8}]


def solve(var=5.2):
    s, q = 20 - 9, 5 * (16 + var) - 41
    return sqrt(2 * q - s * s)


def check(var=5.2):
    hits = {abs(11 - 2 * a) for a in range(-20, 32)
            if abs(sum((x - 4) ** 2 for x in (1, 2, 6, a, 11 - a)) / 5 - var) < 1e-9}
    assert len(hits) == 1
    return hits.pop()
