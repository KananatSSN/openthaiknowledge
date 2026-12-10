"""ข้อ 20 — x(y − z) + y(z − x) + z(x − y) = 0 for any numbers.

The answer is the value. ``check`` evaluates with floats."""

from fractions import Fraction

PARAMS = {'x': (149, 941), 'y': (914, 194), 'z': (419, 491)}
ANSWER = 0
VARIANTS = [{'x': (1, 2)}, {'y': (7, 3)}, {'z': (5, 11)}]


def solve(x=(149, 941), y=(914, 194), z=(419, 491)):
    a, b, c = Fraction(*x), Fraction(*y), Fraction(*z)
    v = a * (b - c) + b * (c - a) + c * (a - b)
    return int(v)


def check(x=(149, 941), y=(914, 194), z=(419, 491)):
    a, b, c = x[0] / x[1], y[0] / y[1], z[0] / z[1]
    v = a * (b - c) + b * (c - a) + c * (a - b)
    return int(round(v)) if abs(v) < 1e-9 else v
