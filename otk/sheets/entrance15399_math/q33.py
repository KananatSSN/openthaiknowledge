"""ข้อ 33 — 1 and 2 hold for all vectors; for unit vectors |u − v|² = 2 − 2 cos θ = 4 sin²(θ/2).

``check`` draws pairs of vectors."""
from math import cos, hypot, sin

PARAMS = {'a': 1, 'b': 1}                       # the lengths
ANSWER = '4'
VARIANTS = [{'a': 2, 'b': 3}]


def solve(a=1, b=1):
    return '4' if a == b == 1 else '1, 2'


def check(a=1, b=1):
    good = [True] * 3
    for s, t in ((0.3, 0.5), (1, 2), (2, 3)):
        u, v = (a * cos(s), a * sin(s)), (b * cos(s + t), b * sin(s + t))
        p, q = hypot(u[0] + v[0], u[1] + v[1]), hypot(u[0] - v[0], u[1] - v[1])
        d = ((u[0] + v[0]) * (u[0] - v[0]) + (u[1] + v[1]) * (u[1] - v[1]) - a * a + b * b,
             u[0] * v[0] + u[1] * v[1] - (p * p - q * q) / 4, q / 2 - abs(sin(t / 2)))
        good = [g and abs(x) < 1e-9 for g, x in zip(good, d)]
    return '4' if all(good) else ', '.join(str(i) for i, g in enumerate(good, 1) if g)
