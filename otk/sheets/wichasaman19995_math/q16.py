"""ข้อ 16 — |u|²|v|² = (u · v)² + |u × v|², so the third side is u · v = 1 + (sin 150° + sin 30°)/2 = 3/2.

The answer is the remaining leg. ``check`` builds both vectors and takes √((|u||v|)² − |u × v|²)."""

import math

PARAMS = {'a': 75, 'b': 15}
ANSWER = 1.5
VARIANTS = [{'a': 60, 'b': 30}, {'a': 80, 'b': 20}, {'a': 45, 'b': 10}]


def solve(a=75, b=15):
    r = math.radians
    return 1 + (math.sin(2 * r(a)) + math.sin(2 * r(b))) / 2


def check(a=75, b=15):
    r = math.radians
    u = (1, math.cos(r(a)), math.cos(r(b)))
    v = (1, math.sin(r(a)), math.sin(r(b)))
    cross = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    norm = lambda w: math.sqrt(sum(x * x for x in w))
    return math.sqrt((norm(u) * norm(v)) ** 2 - norm(cross) ** 2)
