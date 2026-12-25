"""ข้อ 14 — both sides are multiples (2 and 6) of the corner entry of A, so it is 0: x⁴ − xⁿ⁺¹ = 0 and n = 3.

``p`` is the 2 of x². ``check`` solves for the last column of A with x = 2."""
from fractions import Fraction

PARAMS = {'p': 2}
ANSWER = 3
VARIANTS = [{'p': 1}, {'p': 3}, {'p': 4}]


def solve(p):
    return 2 * p - 1


def check(p):
    x, out = 2, []
    for n in range(1, 20):
        w = Fraction(1, x)
        v = -Fraction(x ** p) * w / x
        u = -(x ** p * v + x ** n * w) / x
        if u * 2 == 2 * u * 3:
            out.append(n)
    return out[0] if len(out) == 1 else None
