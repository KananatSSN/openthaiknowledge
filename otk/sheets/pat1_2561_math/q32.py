"""ข้อ 32 — |x|·||x| − 2| = (x − 1)(x − 2): x ≥ 2 gives x = 2, 0 ≤ x < 2 gives x = 1/2, x < 0 gives none; the sum is 2.5.

The equation is |x² − k|x|| = x² − (k + 1)x + k. ``check`` finds exact roots on a grid of quarters and confirms that
the difference changes sign nowhere else."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = Fraction(5, 2)
VARIANTS = [{'k': 1}, {'k': 3}, {'k': 5}]


def solve(k):
    return k + Fraction(1, 2)


def check(k):
    g = lambda x: abs(x * x - k * abs(x)) - (x * x - (k + 1) * x + k)
    xs = [Fraction(i, 4) for i in range(-80, 81)]
    roots = [x for x in xs if g(x) == 0]
    for a, b in zip(xs, xs[1:]):
        assert g(a) * g(b) >= 0
    return sum(roots)
