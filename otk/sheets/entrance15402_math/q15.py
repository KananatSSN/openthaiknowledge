"""ข้อ 15 — f(g(x)) = √(1/(1 − x²) − 1) = |x|/√(1 − x²) for |x| < 1, and x and y trade places in the inverse: option 1. (The key has 5.)

``check`` takes pairs of the relations and tests the options."""
from math import sqrt

PARAMS = {'bars': True}                         # |y| in option 1, or y
ANSWER = '1'
VARIANTS = [{'bars': False}]


def solve(bars=True):
    return '1' if bars else '5'


def check(bars=True):
    def f(x):
        return sqrt(x * x - 1)

    def g(x):
        return 1 / sqrt(1 - x * x)
    X = [k / 10 for k in range(-9, 10) if k]
    P = [(x, f(g(x))) for x in X]
    t = (all(abs(x - (abs(y) if bars else y) / sqrt(1 - y * y)) < 1e-9 for y, x in P),
         all(abs(y - x / sqrt(1 - x * x)) < 1e-9 for x, y in P), all(abs(y - 1 / abs(-x)) < 1e-9 for x, y in P),
         all(abs(x * x - 1 + 1 / y ** 2) < 1e-9 for y, x in ((x, g(x)) for x in X)))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or '5'
