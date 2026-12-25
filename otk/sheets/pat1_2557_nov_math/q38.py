"""ข้อ 38 — (2 + 3d)² = (2 + d)(2 + 7d) gives d = 2 and aₖ = 2k. The sums are n²(2n² − 1) and 2n²(n + 1)², so
(2n² − 1)/(2(n + 1)²) = 391/450 and n = 14.

``check`` finds d by trial and adds the cubes."""
import math
from fractions import Fraction

PARAMS = {'ratio': Fraction(391, 450)}
ANSWER = 14
VARIANTS = [{'ratio': Fraction(49, 72)}, {'ratio': Fraction(161, 200)}, {'ratio': Fraction(799, 882)}]


def solve(ratio):
    a, b, c = 2 - 2 * ratio, -4 * ratio, -1 - 2 * ratio
    d = b * b - 4 * a * c
    return (-b + Fraction(math.isqrt(d.numerator), math.isqrt(d.denominator))) / (2 * a)


def check(ratio):
    d = next(d for d in range(1, 50) if (2 + 3 * d) ** 2 == (2 + d) * (2 + 7 * d))
    top = bottom = 0
    for n in range(1, 500):
        a = 2 + (n - 1) * d
        top, bottom = top + (a - 1) ** 3, bottom + a ** 3
        if Fraction(top, bottom) == ratio:
            return n
    return None
