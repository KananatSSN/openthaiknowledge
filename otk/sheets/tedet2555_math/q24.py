"""ข้อ 24 — Half of a cylinder of the height 6 runs out. The answer is the option number.

``check`` adds thin strips of the empty wedge; o lists the options as multiples of π."""
from math import pi, sqrt

PARAMS = {'o': (12, 18, 27, 42, 54)}
ANSWER = 3
VARIANTS = [{'o': (27, 18, 12, 42, 54)}]


def solve(o=(12, 18, 27, 42, 54)):
    return o.index(3 ** 2 * (2 * 3) // 2) + 1


def check(o=(12, 18, 27, 42, 54)):
    n, r = 20000, 3
    out = 0.0
    for k in range(n):
        x = -r + 2 * r * (k + 0.5) / n
        out += 2 * sqrt(r * r - x * x) * (x + r) * 2 * r / n
    return min(range(5), key=lambda k: abs(o[k] * pi - out)) + 1

