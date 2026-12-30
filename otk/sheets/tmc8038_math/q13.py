"""ข้อ 13 — x = 12, and 12y + 12/25 = 11y gives y = −0.48, so x + y = 11.52 (option จ speaks only of x).

``check`` works backwards and adds the fractions; right is the 11 in 11y."""
from fractions import Fraction

PARAMS = {'right': 11}
ANSWER = Fraction(288, 25)
VARIANTS = [{'right': 10}]


def solve(right=11):
    x = Fraction(32, 9) * Fraction(3, 4) + 10 - Fraction(22, 15) / Fraction(11, 5)
    return x + Fraction(12, 25) / (right - 12)


def check(right=11):
    x = next(Fraction(n, 15) for n in range(1, 1000)
             if ((2 - Fraction(8, 15)) / Fraction(11, 5) + Fraction(n, 15) - 10) / Fraction(3, 4) == 3 + Fraction(5, 9))
    total = sum(Fraction(1, k * (k + 2)) for k in range(1, 24, 2))
    y = next(Fraction(-n, 100) for n in range(1, 1000) if 12 * Fraction(-n, 100) + total == right * Fraction(-n, 100))
    return x + y

