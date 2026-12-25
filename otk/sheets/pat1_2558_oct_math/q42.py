"""ข้อ 42 — multiplying out, (√2 + 1)x − 1 < √(1 − x²), which holds on [−1, 0] and up to x = 1/√2. So a² + b² = ½ + 1 = 1.5.

The √2 is √m. ``check`` scans the printed inequality for the ends of A."""
import math

PARAMS = {'m': 2}
ANSWER = 1.5
TOL = 1e-6
VARIANTS = [{'m': 1}, {'m': 3}, {'m': 8}]


def solve(m):
    k = math.sqrt(m) + 1
    return (2 * k / (k * k + 1)) ** 2 + 1


def check(m):
    def holds(x):
        return abs(x) <= 1 and math.sqrt(m) * x / (math.sqrt(1 + x) + math.sqrt(1 - x)) < math.sqrt(1 - x)
    xs = [-2 + k / 200 + 0.0007 for k in range(800)]
    ends = []
    for a, b in zip(xs, xs[1:]):
        if holds(a) != holds(b):
            left = holds(a)
            for _ in range(60):
                c = (a + b) / 2
                a, b = (c, b) if holds(c) == left else (a, c)
            ends.append(a)
    return sum(e * e for e in ends) if len(ends) == 2 else None
