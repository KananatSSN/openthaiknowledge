"""ข้อ 23 — The graph stops where cos 2x < 0 and never goes below the axis: √(cos 2x). y² = cos 2x would also have the lower half.

``check`` lists the heights of each graph at some x."""
from math import cos, pi, sqrt

PARAMS = {'lower': False}                       # the picture also shows the lower half
ANSWER = '3'
VARIANTS = [{'lower': True}]


def solve(lower=False):
    return '4' if lower else '3'


def check(lower=False):
    def root(x):
        return [sqrt(cos(2 * x))] if cos(2 * x) >= 0 else []
    F = (lambda x: [cos(2 * x)], lambda x: [abs(cos(2 * x))], root, lambda x: [s * v for v in root(x) for s in (1, -1)], lambda x: [cos(2 * x) ** 2])
    X = [k * pi / 40 + 0.01 for k in range(-90, 90)]

    def seen(x):                                # the arcs stand on (−π/4, π/4) + kπ
        return abs((x + pi / 2) % pi - pi / 2) < pi / 4
    ok = []
    for i, f in enumerate(F, 1):
        if all((len(f(x)) > 0) == seen(x) and any(v < 0 for v in f(x)) == (lower and seen(x)) for x in X):
            ok.append(str(i))
    return ', '.join(ok)
