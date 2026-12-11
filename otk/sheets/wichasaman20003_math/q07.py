"""ข้อ 7 — class marks 9.5, 29.5, 49.5, 69.5, 89.5 weighted by 0.1, 0.1, 0.3, 0.3, 0.2 give 57.5.

The answer is the grouped mean. ``check`` uses class marks measured from the class boundaries
(−0.5, 19.5, …) instead."""

from fractions import Fraction as F

PARAMS = {'rel': (F(1, 10), F(1, 10), F(3, 10), F(3, 10), F(1, 5)), 'width': 20}
ANSWER = F(115, 2)
VARIANTS = [{'rel': (F(1, 5),) * 5}, {'width': 10}, {'rel': (F(0), F(1, 4), F(1, 4), F(1, 4), F(1, 4))}]


def solve(rel=PARAMS['rel'], width=20):
    return sum(r * (width * i + F(width - 1, 2)) for i, r in enumerate(rel))


def check(rel=PARAMS['rel'], width=20):
    total = F(0)
    for i, r in enumerate(rel):
        lo, hi = F(-1, 2) + width * i, F(-1, 2) + width * (i + 1)
        total += r * (lo + hi) / 2
    return total / sum(rel)
