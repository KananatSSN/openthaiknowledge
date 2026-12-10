"""ข้อ 3.5 — x + √(x² − 2x + 1) = x + |x − 1| = 1 for x < 1, so the limit at −∞ is 1.

The answer is the limit of x + √(x² + bx + c) at −∞, which is −b/2. ``check`` rationalises and evaluates at large negative x."""

PARAMS = {'b': -2.0, 'c': 1.0}
ANSWER = 1.0
VARIANTS = [{'b': 4.0}, {'c': 5.0}, {'b': -6.0, 'c': 2.0}]
TOL = 1e-6


def solve(b=-2.0, c=1.0):
    return -b / 2


def check(b=-2.0, c=1.0):
    x = -1e8
    return (-b * x - c) / (x - (x * x + b * x + c) ** 0.5)
