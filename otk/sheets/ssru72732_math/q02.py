"""ข้อ 1.2 — f(x, y) = x√y + y√x: f(1, 4) = 1·2 + 4·1 = 6.

The answer is f at the point. ``check`` evaluates with exponentials and logarithms (√v = e^{(ln v)/2}).
"""

import math

PARAMS = {"p": (1.0, 4.0)}
ANSWER = 6.0
VARIANTS = [{"p": (4.0, 9.0)}, {"p": (2.0, 2.0)}, {"p": (0.25, 1.0)}]
TOL = 1e-12


def solve(p=(1.0, 4.0)):
    x, y = p
    return x * math.sqrt(y) + y * math.sqrt(x)


def check(p=(1.0, 4.0)):
    x, y = p
    return x * math.exp(math.log(y) / 2) + y * math.exp(math.log(x) / 2)
