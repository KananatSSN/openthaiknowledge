"""ข้อ 6 — 3 : 7/2 : 5/3 = 18 : 21 : 10.

``check`` searches the smallest whole areas; f lists the three parts."""
from fractions import Fraction
from math import gcd, lcm

PARAMS = {'f': ((1, 3), (2, 7), (3, 5))}
ANSWER = 49
VARIANTS = [{'f': ((1, 3), (2, 7), (2, 5))}]


def solve(f=((1, 3), (2, 7), (3, 5))):
    v = [Fraction(d, n) for n, d in f]
    m = lcm(*(x.denominator for x in v))
    w = [int(x * m) for x in v]
    return sum(w) // gcd(*w)


def check(f=((1, 3), (2, 7), (3, 5))):
    for total in range(1, 400):
        # the common part has the area total * t for the smallest whole ratio
        for i in range(1, total):
            for j in range(1, total - i):
                c = total - i - j
                if i * f[0][0] * f[1][1] == j * f[1][0] * f[0][1] and i * f[0][0] * f[2][1] == c * f[2][0] * f[0][1]:
                    return total
    return None

