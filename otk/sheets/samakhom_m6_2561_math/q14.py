"""ข้อ 14 — the value is 2 cos(x + y)/(1 + sin(x + y)), and tan(x + y) = 1, so it is √2/(1 + √2/2) = 2(√2 − 1).

``tx`` and ``ty`` are the two tangents. ``check`` works the printed form out."""
import math
from fractions import Fraction

PARAMS = {'tx': Fraction(1, 2018), 'ty': Fraction(2017, 2019)}
ANSWER = 2 * (math.sqrt(2) - 1)
VARIANTS = [{'tx': Fraction(1, 2), 'ty': Fraction(1, 3)}, {'tx': 1, 'ty': Fraction(1, 7)}, {'tx': Fraction(3, 4), 'ty': Fraction(5, 12)}]


def solve(tx, ty):
    a, b = 1 - tx * ty, tx + ty                           # cosine and sine of the sum, up to a factor
    r = math.sqrt(a * a + b * b)
    return 2 * a / (r + b)


def check(tx, ty):
    x, y = math.atan(tx), math.atan(ty)
    s, c = math.sin, math.cos
    return (c(x) - s(y)) / (c(y) + s(x)) + (c(y) - s(x)) / (c(x) + s(y))
