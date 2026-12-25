"""ข้อ 27 — squaring gives 2√((x + 1)(3x − 1)) = 3x − 1, so x = ⅓ or 4(x + 1) = 3x − 1, x = −5, which is outside the domain. y = 3·⅓ + 1 = 2.

The first root is √(x + ``c``), with 7x + c − 2 on the right. ``check`` tests twelfths."""
from decimal import Decimal, getcontext
from fractions import Fraction

PARAMS = {'c': 1}
ANSWER = 2
VARIANTS = [{'c': 2}, {'c': -1}, {'c': -2}]


def solve(c):
    S = {x for x in (Fraction(1, 3), Fraction(-1 - 4 * c)) if x + c >= 0 and 3 * x >= 1}
    return sum(3 * x + 1 for x in S)


def check(c):
    getcontext().prec = 40
    root = lambda v: (Decimal(v.numerator) / v.denominator).sqrt()
    total = 0
    for k in range(4, 600):
        x = Fraction(k, 12)
        parts = (x + c, 3 * x - 1, 7 * x + c - 2)
        if min(parts) >= 0:
            a, b, d = map(root, parts)
            if abs(a + b - d) < Decimal(10) ** -30:
                total += 3 * x + 1
    return total
