"""ข้อ 29 — the denominators are equal: a = t − 50, b = t + 51, c = t − 52, d = t + 53, so c < a < b < d.

``shifts`` are the numbers added to a, b, c, d. ``check`` picks several common values and sorts the numbers."""
from fractions import Fraction

PARAMS = {'shifts': (50, -51, 52, -53)}
ANSWER = 'c < a < b < d'
VARIANTS = [{'shifts': (1, 2, 3, 4)}, {'shifts': (-5, 0, 5, 2)}, {'shifts': (10, -10, 20, 15)}]


def solve(shifts):
    return ' < '.join(name for _, name in sorted(zip((-s for s in shifts), 'abcd')))


def check(shifts):
    orders = set()
    for t in (-100, Fraction(-1, 3), 7, 1000):
        values = {n: t - s for n, s in zip('abcd', shifts)}
        assert len({Fraction(1) / (values[n] + s) for n, s in zip('abcd', shifts)}) == 1
        orders.add(' < '.join(sorted(values, key=values.get)))
    return orders.pop() if len(orders) == 1 else None
