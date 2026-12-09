"""ข้อ 8 — 9√2/(2√3 − 3) = 6√6 + 9√2 and 2√3/(√2 − 1) = 2√6 + 2√3, so the difference is 9√2 − 2√3 + 4√6: a = 9, b = −2, c = 4 and
3a − 2b − c = 27.

The answer is 3a − 2b − c. ``solve`` rationalises exactly in the basis 1, √2, √3, √6; ``check`` evaluates numerically and finds the whole
a, b, c that fit.
"""

import math
from fractions import Fraction

PARAMS = {"p": 9, "q": 2}
ANSWER = 27
VARIANTS = [{"p": 3}, {"q": 4}, {"p": 6, "q": 1}]


def solve(p=9, q=2):
    # p√2(2√3 + 3)/3 − q√3(√2 + 1) = (p/3)(2√6 + 3√2) − q(√6 + √3)
    a = Fraction(p * 3, 3)
    b = Fraction(-q)
    c = Fraction(2 * p, 3) - q
    if any(v.denominator != 1 for v in (a, b, c)):
        return None
    return int(3 * a - 2 * b - c)


def check(p=9, q=2):
    r2, r3, r6 = math.sqrt(2), math.sqrt(3), math.sqrt(6)
    v = p * r2 / (2 * r3 - 3) - q * r3 / (r2 - 1)
    for a in range(-40, 41):
        for b in range(-40, 41):
            c = (v - a * r2 - b * r3) / r6
            if abs(c - round(c)) < 1e-9:
                return 3 * a - 2 * b - round(c)
    return None
