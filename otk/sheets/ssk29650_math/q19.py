"""ข้อ 1.19 — 1/2 + 3/5 = 1.1, 1.07 − 0.48 = 0.59, 12.7 + 3.5 = 16.2 = 16 1/5, and 14/8 = 1.75 (statement 4).

The answer is the true statement. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'d': 1}
ANSWER = 4
VARIANTS = [{'d': 2}, {'d': 3}, {'d': 5}]
NOTE = 'The variants only rescale the fraction in statement 4.'


def solve(d=1):
    sts = [Fraction(1, 2) + Fraction(3, 5) == Fraction(11, 100), Fraction(107, 100) - Fraction(48, 100) == Fraction(61, 100),
           Fraction(127, 10) + Fraction(35, 10) == 15 + Fraction(1, 5), Fraction(14 * d, 8 * d) == Fraction(175, 100)]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(d=1):
    c = lambda x, y: abs(x - y) < 1e-9
    sts = [c(0.5 + 0.6, 0.11), c(1.07 - 0.48, 0.61), c(12.7 + 3.5, 15.2), c(14 * d / (8 * d), 1.75)]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
