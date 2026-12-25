"""ข้อ 42 — a = f(g(4)) = f(9) = 22 and f(g(44)) = f(89) = 262.

4 is ``v``. ``check`` finds a by trial with the inverse functions."""
from fractions import Fraction

PARAMS = {'v': 4}
ANSWER = 262
VARIANTS = [{'v': 0}, {'v': 1}, {'v': -3}]


def solve(v):
    fg = lambda x: 3 * (2 * x + 1) - 5
    return fg(2 * fg(v))


def check(v):
    a = next(a for a in range(-500, 500) if (Fraction(a + 5, 3) - 1) / 2 == v)
    # f(g(x)) = 6x − 2
    return 12 * a - 2
