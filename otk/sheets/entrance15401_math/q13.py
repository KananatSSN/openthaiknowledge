"""ข้อ 13 — 1/(x − 3) takes every value but 0. f(g(x)) = 1/(x − 3)² + 6, g(f(x)) = 1/(x² + 3), and f(x) ≥ 6.

``check`` solves f(x) = v and g(x) = v for many v."""
from fractions import Fraction as F

PARAMS = {'h': 0}                               # g(x) = 1/(x − 3) + h
ANSWER = '5'
VARIANTS = [{'h': 3}]


def solve(h=0):
    return {0: '5', 3: '4'}.get(h, 'ไม่มี')      # the value g never takes is h


def check(h=0):
    def f(x):
        return x * x + 6

    def g(x):
        return 1 / (x - 3) + h
    X = [F(k, 2) for k in range(-9, 10) if k != 6]
    V = [F(k, 2) for k in range(-12, 13)]
    one = all(f(g(x)) == 6 / (x - 3) ** 2 for x in X)
    two = all(g(f(x)) == 6 / (x * x - 3) for x in X)
    three = all(v >= 6 for v in V)              # x² = v − 6
    range_g = [v for v in V if v != h and g(1 / (v - h) + 3) == v]
    t = (one, two, three, range_g == [v for v in V if v != 3], range_g == [v for v in V if v])
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or 'ไม่มี'
