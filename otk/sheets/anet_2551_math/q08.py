"""ข้อ 8 — a² + 4a + 13 = 25 gives a = 2; f⁻¹(−4) = −3 and f⁻¹(26) = 3, together 0.

25 is ``v``. ``check`` finds everything by bisection."""
import math

PARAMS = {'v': 25}
ANSWER = 0
VARIANTS = [{'v': 18}, {'v': 34}, {'v': 45}]


def solve(v):
    a = math.sqrt(v - 9) - 2
    return (1 - 2 * a) + (13 * a + 1) ** (1 / 3)


def check(v):
    def back(f, y, lo, hi):
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(m) < y else (lo, m)
        return lo
    f = lambda x: x - 1 if x < 0 else x ** 3 - 1
    a = back(lambda x: x * x + 4 * x + 13, v, 0.0, 100.0)
    return back(f, -2 * a, -500.0, 500.0) + back(f, 13 * a, -500.0, 500.0)
