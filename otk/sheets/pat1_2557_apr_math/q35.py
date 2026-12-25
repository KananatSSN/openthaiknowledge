"""ข้อ 35 — g(x) = (x − 1)³ + 1. g⁻¹(1) = f(1) = a + 2 gives (a + 1)³ = 0, a = −1. f(−1) = 3 and g(3) = 9.

f(x) = ax + d and the value under g⁻¹ is ``v``. ``check`` inverts g by bisection."""
import math

PARAMS = {'d': 2, 'v': 1}
ANSWER = 9
TOL = 1e-6
VARIANTS = [{'d': 3}, {'v': 9}, {'v': -7}]


def solve(d, v):
    y = 1 + math.copysign(round(abs(v - 1) ** (1 / 3), 12), v - 1)
    a = y - d
    return (a * a + d - 1) ** 3 + 1


def check(d, v):
    g = lambda x: x ** 3 - 3 * x * (x - 1)
    u, w = 1.0, 1.0                                      # work with x − 1, so that a triple root stays exact
    if v != 1:
        u, w = -50.0, 50.0
        for _ in range(200):
            m = (u + w) / 2
            u, w = (m, w) if g(m) < v else (u, m)
    a = u - d
    return g(a * a + d)
