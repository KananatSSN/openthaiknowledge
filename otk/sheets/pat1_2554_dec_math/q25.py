"""ข้อ 25 — M is the larger and m the smaller of two numbers. a ≈ 1.73, b ≈ 1.41, c ≈ 0.81, d ≈ 1.29: m(d, b) = d, M(c, d) = d,
m(a, m(c, b)) = c, and M(d, c) = d.

``values`` are a, b, c, d. The answer is the name. ``check`` uses the printed M and m."""
import math

PARAMS = {'values': (math.sqrt(3), math.sqrt(2), math.sin(math.radians(54)),
                     2 * (math.sqrt(2) + math.sqrt(6)) / (3 * math.sqrt(2) + math.sqrt(3)))}
ANSWER = 'd'
VARIANTS = [{'values': (4, 3, 2, 1)}, {'values': (1, 2, 3, 4)}, {'values': (5, 2, 1, 7)}]


def solve(values):
    a, b, c, d = values
    best = max(c, min(d, b), min(a, b, c))               # min(a, b, c) never beats c
    return 'abcd'[values.index(best)]


def check(values):
    a, b, c, d = values
    M = lambda x, y: x if x >= y else y
    m = lambda x, y: -M(-x, -y)
    out = M(M(c, m(d, b)), m(a, m(c, b)))
    return next(n for n, v in zip('abcd', values) if v == out)
