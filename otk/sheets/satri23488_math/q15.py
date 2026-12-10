"""ข้อ 15 — the labelled slices add to 80%, so clothes and savings (6000) are 20%: 30000 a month.

The answer is the monthly total. ``check`` tries totals."""

from fractions import Fraction

PARAMS = {'pcts': (20, 45, 5, 10), 'baht': (1000, 5000)}
ANSWER = 30000
VARIANTS = [{'baht': (2000, 5000)}, {'pcts': (25, 40, 5, 10)}, {'pcts': (20, 40, 5, 10)}]


def solve(pcts=(20, 45, 5, 10), baht=(1000, 5000)):
    v = Fraction(sum(baht) * 100, 100 - sum(pcts))
    return int(v) if v.denominator == 1 else float(v)


def check(pcts=(20, 45, 5, 10), baht=(1000, 5000)):
    return next(t for t in range(1, 10 ** 6) if t * (100 - sum(pcts)) == 100 * sum(baht))
