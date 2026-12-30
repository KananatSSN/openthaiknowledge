"""ข้อ 1 — 100 − 14.3 − 4.8 − 4 − 8.3 − 9.6 = 59 percent.

``check`` adds the fires of each cause; n is the 600."""
from fractions import Fraction

PARAMS = {'n': 600}
ANSWER = 354
VARIANTS = [{'n': 400}]


def solve(n=600):
    return Fraction(59 * n, 100)


def check(n=600):
    share = [Fraction(s) for s in ('14.3', '4.8', '4', '8.3')]
    share.append(2 * share[1])
    return n - sum(n * s / 100 for s in share)

