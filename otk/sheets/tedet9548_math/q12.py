"""ข้อ 12 — 688 less the overlaps 18, 32 and 50.

``check`` measures the picture strip by strip; d is the largest diagonal."""
from fractions import Fraction

PARAMS = {'d': 24}
ANSWER = 588
VARIANTS = [{'d': 28}]


def solve(d=24):
    sizes = [d - 12, d - 8, d - 4, d]
    return sum(Fraction(k * k, 2) for k in sizes) - sum(Fraction((k // 2) ** 2, 2) for k in sizes[:3])


def check(d=24):
    # height of the shaded part over the common diagonal, in steps of half a centimetre
    squares, left = [], 0
    for k in (d - 12, d - 8, d - 4, d):
        squares.append((left + k, k))
        left += k
    high = [max([h - abs(x - m) for m, h in squares] + [0]) for x in range(2 * left + 2 * d)]
    # trapezium rule is exact: the corners are at whole steps
    return sum(a + b for a, b in zip(high, high[1:])) / 4

