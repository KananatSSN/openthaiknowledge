"""ข้อ 2.1 — the overlap is 3/10 of A and 1/15 of B, so A/B = (1/15)/(3/10) = 2/9 and 10m + n = 29.

The answer is 10m + n. ``check`` tries a sample overlap area."""

from fractions import Fraction

PARAMS = {'fa': (3, 10), 'fb': (1, 15)}
ANSWER = 29
VARIANTS = [{'fa': (1, 2)}, {'fb': (1, 4)}, {'fa': (2, 5), 'fb': (1, 6)}]


def solve(fa=(3, 10), fb=(1, 15)):
    r = Fraction(*fb) / Fraction(*fa)
    return 10 * r.numerator + r.denominator


def check(fa=(3, 10), fb=(1, 15)):
    over = Fraction(900)
    A, B = over / Fraction(fa[0], fa[1]), over / Fraction(fb[0], fb[1])
    r = A / B
    return 10 * r.numerator + r.denominator
