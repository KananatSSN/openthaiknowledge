"""ข้อ 1.4 — 2/3 − 1/2 = 1/6 left, plus 1/6: 1/3 kg.

The answer is the weight. ``check`` uses grams."""

from fractions import Fraction

PARAMS = {'a': (2, 3), 'b': (1, 6), 'used': (1, 2)}
ANSWER = 1 / 3
VARIANTS = [{'used': (1, 3)}, {'b': (1, 2)}, {'a': (5, 6)}]
TOL = 1e-12


def solve(a=(2, 3), b=(1, 6), used=(1, 2)):
    return float(Fraction(*a) - Fraction(*used) + Fraction(*b))


def check(a=(2, 3), b=(1, 6), used=(1, 2)):
    g = 1000 * a[0] / a[1] - 1000 * used[0] / used[1] + 1000 * b[0] / b[1]
    return g / 1000
