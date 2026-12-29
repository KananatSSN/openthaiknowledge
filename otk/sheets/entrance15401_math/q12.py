"""ข้อ 12 — 5 is the definition of |x − 3|. In 1 the inverse is (x + 3)/(1 − 2x); 2 differs at x = 5; eˣ sin x goes up and
comes down; in 4, x = −3 must be left out.

``check`` tests numbers."""
from fractions import Fraction as F
from math import exp, pi, sin

PARAMS = {'s': -3}                              # the inverse in 1 is written (x + s)/(1 − 2x)
ANSWER = '5'
VARIANTS = [{'s': 3}]


def solve(s=-3):
    return '1, 5' if s == 3 else '5'


def check(s=-3):
    X = [F(k, 3) for k in range(-30, 31)]
    one = all(((x - 3) / (2 * x + 1) + s) == x * (1 - 2 * (x - 3) / (2 * x + 1)) for x in X)
    two = all(x != 5 and (x * x - 25) / (x - 5) == x + 5 for x in X if x > 4)
    y = [exp(x) * sin(x) for x in (pi * k / 100 for k in range(1, 100))]
    three = all(a < b for a, b in zip(y, y[1:])) or all(a > b for a, b in zip(y, y[1:]))
    four = all(x * x + 2 * x - 3 != 0 for x in X if abs(x) >= 2)
    five = all(abs(x - 3) == (x - 3 if x >= 3 else 3 - x) for x in X)
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if v)
