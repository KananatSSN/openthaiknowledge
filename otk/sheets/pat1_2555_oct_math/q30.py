"""ข้อ 30 — with L = log₂(x² + 2x − 1): x²L/2 − xL = 2x − x² is x(x − 2)(L/2 + 1) = 0. x = 0 is outside the domain, x = 2 works, and L = −2 gives
x² + 2x − 5/4 = 0, x = ½ or −5/2, both in the domain. 4 + ¼ + 25/4 = 10.5.

The right side is ``k``(2x − x²). ``check`` scans the printed equation."""
import math

PARAMS = {'k': 1}
ANSWER = 10.5
TOL = 1e-6
VARIANTS = [{'k': 2}, {'k': 0.5}, {'k': -1}]


def solve(k):
    c = 1 + 2.0 ** (-2 * k)                               # x² + 2x = c
    roots = {-1 + math.sqrt(1 + c), -1 - math.sqrt(1 + c)}
    if all(abs(x - 2) > 1e-9 for x in roots):
        roots.add(2.0)
    return sum(x * x for x in roots)


def check(k):
    def g(x):
        v = x * x + 2 * x - 1
        return x * x * math.log(v, 4) + x * math.log(v, 0.5) - k * (2 * x - x * x)
    total = 0
    edge = math.sqrt(2)
    for lo, hi in ((-1 - edge - 12, -1 - edge - 1e-9), (-1 + edge + 1e-9, -1 + edge + 12)):
        n = 9973
        xs = [lo + (hi - lo) * i / n for i in range(n + 1)]
        for a, b in zip(xs, xs[1:]):
            if g(a) * g(b) < 0:
                for _ in range(60):
                    m = (a + b) / 2
                    a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
                total += a * a
    return total
