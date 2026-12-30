"""ข้อ 1 — 4¹⁹ · 3/(2³ · 3³) = 2³⁵ · 3⁻². The answer is the pair of exponents (of 2, of 3).

``check`` divides exactly and counts the factors; e is the 20."""
from fractions import Fraction

PARAMS = {'e': 20}
ANSWER = (35, -2)
VARIANTS = [{'e': 18}]


def solve(e=20):
    return (2 * (e - 1) - 3, 1 - 3)


def check(e=20):
    v = Fraction(4 ** e - 4 ** (e - 1), 216)
    out = []
    for p in (2, 3):
        k = 0
        while v.numerator % p == 0:
            v, k = v / p, k + 1
        while v.denominator % p == 0:
            v, k = v * p, k - 1
        out.append(k)
    assert v == 1
    return tuple(out)

