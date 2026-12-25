"""ข้อ 5 — f′(x) = x² − 1, so f(x) = x³/3 − x + 5/3 and f(−2) = 1.

``at`` is the −2. ``check`` adds the printed derivative with Simpson's rule."""
from fractions import Fraction

PARAMS = {'at': -2}
ANSWER = 1
VARIANTS = [{'at': 2}, {'at': 4}, {'at': 0}]


def solve(at):
    return Fraction(at ** 3, 3) - at + Fraction(5, 3)


def check(at):
    d = lambda x: (x ** 4 - 1) / (x * x + 1)
    n = 10
    h = Fraction(at - 1, n)
    return 1 + h / 3 * sum(d(1 + k * h) * (1 if k in (0, n) else 4 if k % 2 else 2) for k in range(n + 1))
