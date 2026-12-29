"""ข้อ 22 — x(4 − x) − x/2 = x(3.5 − x) ≥ 0, so the set is [0, 3.5].

The answer is the upper end. ``check`` looks for the largest x that fits."""
from fractions import Fraction

PARAMS = {'zero': 4, 'slope': (1, 2)}
ANSWER = 3.5
VARIANTS = [{'zero': 6}, {'slope': (1, 1)}, {'zero': 5, 'slope': (3, 4)}]


def solve(zero=4, slope=(1, 2)):
    return zero - Fraction(*slope)


def check(zero=4, slope=(1, 2)):
    m = Fraction(*slope)
    fits = [x for x in (Fraction(k, 20) for k in range(-200, 201)) if m * x <= x * (zero - x)]
    assert min(fits) == 0
    return max(fits)
