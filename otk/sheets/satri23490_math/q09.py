"""ข้อ 9 — 1/12 + … + 1/180 = Σ 1/(2k(k + 1)) for k = 2 to 9 = ½(1/2 − 1/10) = 1/5, and 1/5 + 1/95 = 4/19: k + c = 23.

The answer is k + c. The last term is read as printed (1/95). ``check`` adds the printed denominators."""

from fractions import Fraction

PARAMS = {'kmax': 9, 'last': 95}
ANSWER = 23
VARIANTS = [{'last': 220}, {'kmax': 8}, {'last': 57}]
NOTE = 'The last term 1/95 breaks the 2k(k + 1) pattern (which would give 1/220); it is read as printed.'


def solve(kmax=9, last=95):
    s = Fraction(1, 2) * (Fraction(1, 2) - Fraction(1, kmax + 1)) + Fraction(1, last)
    return s.numerator + s.denominator


def check(kmax=9, last=95):
    dens = [2 * k * (k + 1) for k in range(2, kmax + 1)] + [last]
    s = sum(Fraction(1, d) for d in dens)
    return s.numerator + s.denominator
