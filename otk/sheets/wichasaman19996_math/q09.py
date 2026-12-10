"""ข้อ 9 — the mean of a linear transform is the transform of the mean: 0.25 + 1.1 · 4.00 = 4.65 baht.

The answer is the mean selling price. ``check`` prices a concrete batch of eggs whose mean cost is the given mean."""

from fractions import Fraction

PARAMS = {'c': Fraction(1, 4), 'm': Fraction(11, 10), 'mean_b': 4}
ANSWER = Fraction(93, 20)
VARIANTS = [{'mean_b': 5}, {'c': Fraction(1, 2), 'm': Fraction(6, 5)}, {'m': Fraction(13, 10), 'mean_b': 3}]


def solve(c=Fraction(1, 4), m=Fraction(11, 10), mean_b=4):
    return c + m * mean_b


def check(c=Fraction(1, 4), m=Fraction(11, 10), mean_b=4):
    costs = [mean_b + Fraction(d, 4) for d in (-3, -1, 0, 1, 3)]
    assert sum(costs) / len(costs) == mean_b
    return sum(c + m * b for b in costs) / len(costs)
