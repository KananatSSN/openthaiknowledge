"""ข้อ 24 — Dₙ = n(n − 1)/2, so the sum is 2(1/3 − 1/2555) = 5104/7665 and m − n = −2561; the option 2561 has the other sign.

``check`` adds the fractions; last is the 2555."""
from fractions import Fraction

PARAMS = {'last': 2555}
ANSWER = -2561
VARIANTS = [{'last': 300}]


def solve(last=2555):
    f = 2 * (Fraction(1, 3) - Fraction(1, last))
    return f.numerator - f.denominator


def check(last=2555):
    total = Fraction(0)
    for n in range(4, last + 1):
        total += Fraction(1, n * (n - 3) // 2 + n)
    return total.numerator - total.denominator

