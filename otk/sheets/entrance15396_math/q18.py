"""ข้อ 18 — 2 sin 2A cos A = sin 2A gives A = π/3, and √3 + √3 + 0 = 2√3.

``check`` bisects for A."""
from math import pi, sin, sqrt, tan

PARAMS = {'k': 1}                               # sin A − k sin 2A + sin 3A
ANSWER = 2 * sqrt(3)
VARIANTS = [{'k': 1.5}]


def solve(k=1):
    t = sqrt(4 / k ** 2 - 1)                    # tan A, from cos A = k/2
    return t - 2 * t / (1 - t * t) + (3 * t - t ** 3) / (1 - 3 * t * t)


def check(k=1):
    def g(a):
        return sin(a) - k * sin(2 * a) + sin(3 * a)
    r = []
    for j in range(1, 299):
        u, v = (j + 0.3) * pi / 600, (j + 1.3) * pi / 600
        if g(u) * g(v) < 0:
            for _ in range(80):
                m = (u + v) / 2
                u, v = (u, m) if g(u) * g(m) <= 0 else (m, v)
            r.append(u)
    return tan(r[0]) - tan(2 * r[0]) + tan(3 * r[0]) if len(r) == 1 else None
