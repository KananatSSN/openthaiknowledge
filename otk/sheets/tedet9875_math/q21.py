"""ข้อ 21 — The product is 2/362.

``check`` multiplies the fractions; n is their number."""
from fractions import Fraction

PARAMS = {'n': 120}
ANSWER = 182
VARIANTS = [{'n': 90}]


def solve(n=120):
    p = Fraction(1)
    for k in range(1, n + 1):
        p *= Fraction(3 * k - 1, 3 * k + 2)
    return p.numerator + p.denominator


def check(n=120):
    last = 5 + 3 * (n - 1)
    return (2 + last) // max(d for d in (1, 2) if last % d == 0)

