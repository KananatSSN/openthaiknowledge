"""ข้อ 4 — the condition of A holds for all x, y ≥ 0, and B is the disc of radius 1 at (1, 1): π.

``c`` is the 1 in 2x + 2y − 1. ``check`` adds strips, with both conditions tested."""
import math

PARAMS = {'c': 1}
ANSWER = math.pi
TOL = 1e-3
VARIANTS = [{'c': 1.5}, {'c': 1.75}, {'c': 1.2}]


def solve(c):
    return math.pi * (2 - c)


def check(c):
    def inside(x, y):
        return (y >= 0 and abs(math.sqrt(x) - math.sqrt(y)) <= math.sqrt(abs(x - y)) + 1e-12
                and x * x + y * y <= 2 * x + 2 * y - c)
    n, total = 4000, 0
    for k in range(n):
        x = 2 * (k + 0.5) / n
        if inside(x, 1):
            ends = []
            for far in (-0.5, 2.5):
                a, b = 1.0, far
                for _ in range(40):
                    m = (a + b) / 2
                    a, b = (m, b) if inside(x, m) else (a, m)
                ends.append(a)
            total += (ends[1] - ends[0]) * 2 / n
    return total
