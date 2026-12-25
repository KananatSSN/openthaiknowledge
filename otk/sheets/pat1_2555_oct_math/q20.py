"""ข้อ 20 — f = ax² + bx + 1: 4ax + 2b = x + 1, a = ¼, b = ½. ∫ = (1 + 8)/12 + (1 − 4)/4 + 3 = 3.

f(x + 1) − f(x − 1) = x + ``c``. ``check`` steps f from f(0) and fits it."""
from fractions import Fraction

PARAMS = {'c': 1}
ANSWER = 3
VARIANTS = [{'c': 0}, {'c': 5}, {'c': -3}]


def solve(c):
    return Fraction(9, 12) + Fraction(c, 2) * Fraction(1 - 4, 2) + 3


def check(c):
    F = Fraction
    # x = 1 gives f(2) and x = −1 gives f(−2); Simpson on [−2, 1] needs f(1) and f(−½) from the parabola
    f2, f_2 = F(1 + 1 + c), F(1 - (-1 + c))
    a, b = (f2 + f_2 - 2) / 8, (f2 - f_2) / 4
    f = lambda x: a * x * x + b * x + 1
    assert all(f(x + 1) - f(x - 1) == x + c for x in range(-5, 6))
    return F(1, 2) * (f(F(-2)) + 4 * f(F(-1, 2)) + f(F(1)))
