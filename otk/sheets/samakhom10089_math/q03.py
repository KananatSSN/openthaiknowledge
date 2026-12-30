"""ข้อ 3 — The inequality holds exactly on [1/2, 2], and [1, 2] is the only option inside it.

``check`` samples each option; c is the constant in |x² − 3x + c|."""
from fractions import Fraction

PARAMS = {'c': 2}
ANSWER = '[1, 2]'
VARIANTS = [{'c': 0}]
OPTIONS = {'[−1, 1]': (-1, 1), '(−∞, 3/2]': (-1000, Fraction(3, 2)), '[1, 2]': (1, 2), '[1, 5/2]': (1, Fraction(5, 2))}


def solve(c=2):
    # u = 2x − x²: x² − 3x + c ≤ u gives 2x² − 5x + c ≤ 0, and −(x² − 3x + c) ≤ u gives x ≤ c
    root = (25 - 8 * c) ** 0.5
    low, high = (5 - root) / 4, min((5 + root) / 4, c)
    return ', '.join(k for k, (a, b) in OPTIONS.items() if low <= a and b <= high) or 'ไม่มี'


def check(c=2):
    good = []
    for name, (a, b) in OPTIONS.items():
        xs = [a + (b - a) * Fraction(k, 300) for k in range(301)]
        if all(abs(x * x - 3 * x + c) <= 2 * x - x * x for x in xs):
            good.append(name)
    return ', '.join(good) or 'ไม่มี'
