"""ข้อ 34 — t + 4/t = 4 gives t = log_y x = 2, so log_y x³ = 6.

3 is ``n``. ``check`` tries t in twelfths."""
from fractions import Fraction

PARAMS = {'n': 3}
ANSWER = 6
VARIANTS = [{'n': 1}, {'n': 5}, {'n': -2}]


def solve(n):
    return 2 * n


def check(n):
    T = [t for t in (Fraction(k, 12) for k in range(-120, 121)) if t != 0 and t + 4 / t == 4]
    return n * T[0] if len(T) == 1 else None
