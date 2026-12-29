"""ข้อ 16 — The product of the roots is b = 12 and the sum leaves a + 1/a = 26/5, a = 5; then c = 317 and c − a − b = 300.

``check`` tries every whole a and multiplies out the cubic."""
import math
from fractions import Fraction

PARAMS = {'lead': 5, 'second': 86, 'last': 60}
ANSWER = 300
VARIANTS = [{'lead': 2, 'second': 11, 'last': 6}, {'lead': 3, 'second': 22, 'last': 12},
            {'lead': 4, 'second': 25, 'last': 8}]


def solve(lead=5, second=86, last=60):
    b = last / lead
    s = second / lead - b                        # a + 1/a
    a = (s + math.sqrt(s * s - 4)) / 2
    return lead * (1 + b * s) - a - b


def check(lead=5, second=86, last=60):
    for a in range(1, 200):
        r = [Fraction(a), Fraction(1, a), Fraction(last, lead)]
        if lead * sum(r) == second and lead * r[0] * r[1] * r[2] == last:
            return lead * (r[0] * r[1] + r[0] * r[2] + r[1] * r[2]) - a - r[2]
