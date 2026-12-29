"""ข้อ 1 — x is midway between −3 and −2, so |x − 1| = 3.5 < 4; the other four are false.

The answer lists the true options. ``check`` measures distances on the number line."""
from fractions import Fraction

PARAMS = {'x': (-5, 2)}
ANSWER = '|x − 1| < 4'
VARIANTS = [{'x': (-7, 2)}, {'x': (3, 2)}, {'x': (-3, 2)}]


def solve(x=(-5, 2)):
    x = Fraction(*x)
    options = {'|x| < 2': abs(x) < 2, '|−x| < 2': abs(-x) < 2, '|x − 1| < 4': abs(x - 1) < 4,
               '|x + 2| > 1': abs(x + 2) > 1, '|x + 2| = x + 2': abs(x + 2) == x + 2}
    return ', '.join(o for o, t in options.items() if t)


def check(x=(-5, 2)):
    x = Fraction(*x)
    options = {'|x| < 2': -2 < x < 2, '|−x| < 2': -2 < -x < 2, '|x − 1| < 4': -3 < x < 5,
               '|x + 2| > 1': x > -1 or x < -3, '|x + 2| = x + 2': x >= -2}
    return ', '.join(o for o, t in options.items() if t)
