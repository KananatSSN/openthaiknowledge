"""ข้อ 15 — |u⃗ + v⃗|² = 2 + 2cos θ and |u⃗ × v⃗|² = sin²θ, so 2 + 2c = 3(1 − c²): 3c² + 2c − 1 = 0, c = 1/3 (c = −1 would be
parallel).

The answer is cos θ when |u⃗ + v⃗|² = k|u⃗ × v⃗|² for unit vectors. ``check`` builds the vectors at angle θ and
bisects on θ."""

import math

PARAMS = {'k': 3}
ANSWER = 1 / 3
TOL = 1e-8
VARIANTS = [{'k': 2}, {'k': 5}, {'k': 4}]


def solve(k=3):
    # k c² + 2c + (2 − k) = 0, the root other than −1: (k c − (k − 2))(c + 1) = 0
    return (k - 2) / k


def check(k=3):
    def g(t):
        u, v = (1.0, 0.0, 0.0), (math.cos(t), math.sin(t), 0.0)
        s = sum((a + b) ** 2 for a, b in zip(u, v))
        cr = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
        return s - k * sum(x * x for x in cr)
    lo, hi = 1e-9, math.pi - 1e-6                    # g(0) = 4 > 0, g near π → 0⁺ … scan for the crossing
    ts = [lo + i * (hi - lo) / 20000 for i in range(20001)]
    for a, b in zip(ts, ts[1:]):
        if g(a) * g(b) <= 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (a, m) if g(a) * g(m) <= 0 else (m, b)
            return math.cos(a)
    return None
