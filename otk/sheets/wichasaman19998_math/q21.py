"""ข้อ 21 — the line meets |x| + 5 at both ends of [−10, 15]: −10a + b = 15 and 15a + b = 20, so a = 1/5,
b = 17 and a + b = 86/5.

The answer is a + b when |x| + c ≤ ax + b exactly on [r1, r2] (r1 < 0 < r2). ``check`` solves for a by
the slope between the touching points, then confirms the solution set on a grid."""

from fractions import Fraction

PARAMS = {'c': 5, 'r1': -10, 'r2': 15}
ANSWER = Fraction(86, 5)
VARIANTS = [{'c': 0}, {'r1': -3, 'r2': 7}, {'c': -2, 'r1': -6, 'r2': 4}]


def solve(c=5, r1=-10, r2=15):
    # a r + b = |r| + c at both ends (Cramer's rule)
    det = r1 - r2
    a = Fraction((abs(r1) + c) - (abs(r2) + c), det)
    b = Fraction(r1 * (abs(r2) + c) - r2 * (abs(r1) + c), det)
    return a + b


def check(c=5, r1=-10, r2=15):
    f = lambda x: abs(x) + c
    a = Fraction(f(r2) - f(r1), r2 - r1)
    b = f(r1) - a * r1
    for i in range(-400, 401):
        x = Fraction(i, 8)
        assert (f(x) <= a * x + b) == (r1 <= x <= r2), x
    return a + b
