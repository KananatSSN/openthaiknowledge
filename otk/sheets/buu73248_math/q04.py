"""ข้อ 4 — ตัวประกอบปริพันธ์ของ (x + a) sin y dx + x cos y dy = 0 (a = 2): (M_y − N_x)/N = (x + a − 1)/x = 1 + (a − 1)/x,
so μ = x^{a−1}eˣ = x eˣ. The answer is (power of x, rate of the exponential) = (1, 1).

``check`` searches μ = xᵖe^{qx} over p ∈ {0, …, 4}, q ∈ {−2, …, 2} for one that makes the equation exact (finite differences).
"""

import math

PARAMS = {"a": 2.0}
ANSWER = (1.0, 1.0)
VARIANTS = [{"a": 1.0}, {"a": 3.0}, {"a": 5.0}]


def solve(a=2.0):
    return (a - 1, 1.0)


def check(a=2.0):
    h = 1e-6
    for p in range(5):
        for q in range(-2, 3):
            def m(x, y, p=p, q=q):
                return x ** p * math.exp(q * x) * (x + a) * math.sin(y)

            def n(x, y, p=p, q=q):
                return x ** p * math.exp(q * x) * x * math.cos(y)

            if all(abs((m(x, y + h) - m(x, y - h)) / (2 * h) - (n(x + h, y) - n(x - h, y)) / (2 * h)) < 1e-5
                   for x, y in ((0.7, 0.3), (1.3, -0.8), (0.4, 1.1))):
                return (float(p), float(q))
    return None
