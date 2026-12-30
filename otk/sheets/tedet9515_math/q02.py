"""ข้อ 2 — D must be (b² − 4ac)/(4a²). The answer is the option number.

``check`` computes the steps with numbers; k is the power of a in the fourth option."""
from fractions import Fraction
from math import isqrt

PARAMS = {'k': 1}
ANSWER = 4
VARIANTS = [{'k': 2}]


def solve(k=1):
    return 4 if k != 2 else None


def check(k=1):
    bad = set()
    for a, b, c in ((2, 7, 3), (3, 10, 3), (-2, 5, 3)):
        A = Fraction(-c, a)
        C = Fraction(b, 2 * a)
        B, D = C * C, C * C + A
        e = isqrt(b * b - 4 * a * c)
        roots = {x + C for x in (Fraction(-b + e, 2 * a), Fraction(-b - e, 2 * a))}
        said = (Fraction(-c, a), Fraction(b * b, 4 * a * a), Fraction(b, 2 * a), Fraction(b * b - 4 * a * c, 4 * a ** k), {Fraction(e, 2 * a), Fraction(-e, 2 * a)})
        bad |= {i for i, (u, v) in enumerate(zip(said, (A, B, C, D, roots)), 1) if u != v}
    return bad.pop() if len(bad) == 1 else None

