"""ข้อ 3 — |u⃗ · v⃗|² + |u⃗ × v⃗|² = |u⃗|²|v⃗|²(cos² + sin²) = 5 · 3 = 15.

The answer is |u⃗|²|v⃗|². ``check`` builds random vectors of the given lengths and computes both terms."""

import math
import random

PARAMS = {'u2': 5, 'v2': 3}
ANSWER = 15
VARIANTS = [{'u2': 2}, {'u2': 7, 'v2': 11}, {'u2': 1, 'v2': 1}]


def solve(u2=5, v2=3):
    return u2 * v2


def check(u2=5, v2=3):
    rng = random.Random(3)
    def vec(n2):
        v = [rng.gauss(0, 1) for _ in range(3)]
        s = math.sqrt(n2 / sum(x * x for x in v))
        return [x * s for x in v]
    u, v = vec(u2), vec(v2)
    dot = sum(a * b for a, b in zip(u, v))
    cr = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    return dot * dot + sum(x * x for x in cr)
