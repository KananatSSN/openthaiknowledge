"""ข้อ 11 — |z| = |z − 2i| gives Im z = 1, and z⁸ > 0 leaves the directions 45°, 90°, 135°: √2 + 1 + √2.

``check`` scans the line Im z = 1; n is the power."""
from math import pi, sin

PARAMS = {'n': 8}
ANSWER = 1 + 2 * 2 ** 0.5
VARIANTS = [{'n': 6}]


def solve(n=8):
    return sum(1 / sin(2 * pi * k / n) for k in range(1, (n + 1) // 2))


def check(n=8):
    def power(x):
        return complex(x, 1) ** n
    total = 0
    for k in range(-20000, 20000):
        lo, hi = k / 1000 + 0.0003, k / 1000 + 0.0013
        if (power(lo).imag < 0) != (power(hi).imag < 0):
            down = power(lo).imag > 0
            for _ in range(60):
                x = (lo + hi) / 2
                lo, hi = (x, hi) if (power(x).imag > 0) == down else (lo, x)
            z = complex(lo, 1)
            if (z ** n).real > 0:
                assert abs(z ** n - (z - 2j) ** n) < 1e-6 * abs(z) ** n
                total += abs(z)
    return total
