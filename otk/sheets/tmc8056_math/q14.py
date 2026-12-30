"""ข้อ 14 — The roots are 5, 12 and 13, a right triangle with the area 30.

``check`` searches the roots and uses Heron's formula; the coefficients are the parameter."""
from math import isqrt

PARAMS = {'c': (30, 281, 780)}
ANSWER = 30
VARIANTS = [{'c': (12, 47, 60)}]


def solve(c=(30, 281, 780)):
    # Heron: s(s − a)(s − b)(s − c) = s · p(s) for the cubic p and s half of the sum of the roots
    s = c[0] // 2
    return isqrt(s * (s ** 3 - c[0] * s * s + c[1] * s - c[2]))


def check(c=(30, 281, 780)):
    r = [x for x in range(1, 200) if x ** 3 - c[0] * x * x + c[1] * x - c[2] == 0]
    assert len(r) == 3 and r[0] + r[1] > r[2]
    # height on the longest side by coordinates
    x = (r[0] ** 2 + r[2] ** 2 - r[1] ** 2) / (2 * r[2])
    return round(r[2] * (r[0] ** 2 - x * x) ** 0.5 / 2, 6)
