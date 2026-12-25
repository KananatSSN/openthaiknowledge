"""ข้อ 10 — a + √(a − 5) = 25; with s = √(a − 5), s² + s = 20 and s = 4: a = 21.

``v`` is the 5. ``check`` builds the nested roots and finds a by bisection."""
import math

PARAMS = {'v': 5}
ANSWER = 21
VARIANTS = [{'v': 2}, {'v': 3}, {'v': 7}]


def solve(v):
    return v * v - v + 1


def check(v):
    def nest(a):
        x = 0.0
        for _ in range(200):
            x = math.sqrt(a + math.sqrt(a - x))
        return x
    lo, hi = 2.0, 1000.0
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if nest(a) < v else (lo, a)
    return lo
