"""ข้อ 40 — Totals are N·x̄, the spreads compare by V, and the pooled variance follows from all three; the range does not.

``check`` compares two sets with the same N, mean and variance."""
from math import sqrt

PARAMS = {'extremes': False}                    # the table also gives the highest and lowest marks
ANSWER = '1'
VARIANTS = [{'extremes': True}]


def solve(extremes=False):
    return 'ไม่มี' if extremes else '1'


def check(extremes=False):
    a, b, other = [0, 0, 2, 2], [1 - sqrt(2), 1, 1, 1 + sqrt(2)], [3, 5, 10]

    def var(v):
        m = sum(v) / len(v)
        return sum((x - m) ** 2 for x in v) / len(v)
    if extremes:                                # then two rooms with one table must have one range
        b = [0, 2, 0, 2]
    facts = (lambda v: max(v) - min(v), sum, var, lambda v: var(v + other))
    if abs(sum(a) - sum(b)) > 1e-9 or abs(var(a) - var(b)) > 1e-9:
        return None
    return ', '.join(str(i) for i, f in enumerate(facts, 1) if abs(f(a) - f(b)) > 1e-9) or 'ไม่มี'
