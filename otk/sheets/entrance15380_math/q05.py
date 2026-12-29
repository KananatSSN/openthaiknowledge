"""ข้อ 5 — f = 5, f′ = 6, g = 1 and g′ = 1/2 at 1: (6 + 2.5) + (6 − 2.5) = 12.

``check`` uses a small difference quotient."""
from math import sqrt

PARAMS = {'a': 3, 'b': 2, 'x': 1}
ANSWER = 12
TOL = 1e-6
VARIANTS = [{'a': 4}, {'x': 4}]


def solve(a=3, b=2, x=1):
    f, df, g, dg = a * x * x + b, 2 * a * x, sqrt(x), 1 / (2 * sqrt(x))
    return df * g + f * dg + (df * g - f * dg) / (g * g)


def check(a=3, b=2, x=1):
    def h(t):
        return (a * t * t + b) * (sqrt(t) + 1 / sqrt(t))
    e = 1e-5
    return (h(x + e) - h(x - e)) / (2 * e)
