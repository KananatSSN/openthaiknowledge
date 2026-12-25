"""ข้อ 17 — the left side is −sec² x − tan² x = −1 − 2 tan² x, so tan² x = 1: π/4, 3π/4, 5π/4 and 7π/4 add to 4π.

``v`` is the −3 and ``n`` the 2 of 2π. ``check`` finds the roots of the printed equation by bisection."""
import math

PARAMS = {'v': -3, 'n': 2}
ANSWER = 4 * math.pi
VARIANTS = [{'v': -7}, {'n': 1}, {'n': 3}]


def solve(v, n):
    # tan x = ±√((−v − 1)/2): the roots in (0, nπ) pair up to nπ
    return n * n * math.pi if v < -1 else 0


def check(v, n):
    def g(x):
        s, c = math.sin(x) ** 2, math.cos(x) ** 2
        return 1 / s - 1 / c - c / s - s / c - c - s - v
    xs = [n * math.pi * (k + 0.37) / 3000 for k in range(3000)]
    total = 0
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            total += a
    return total
