"""ข้อ 6 — (z + 1)/(z − 1) = 2ω, so z₁z₂ = |2ω + 1|²/|2ω − 1|² = 3/7.

8 is ``c``. ``check`` expands to a cubic and divides the product of its roots by the real one."""
from fractions import Fraction

PARAMS = {'c': 8}
ANSWER = Fraction(3, 7)
VARIANTS = [{'c': 27}, {'c': 64}, {'c': 2}]


def solve(c):
    t = c ** (1 / 3)
    return (t * t - t + 1) / (t * t + t + 1)


def check(c):
    # (1 − c)z³ + 3(1 + c)z² + 3(1 − c)z + (1 + c) = 0
    f = lambda z: (z + 1) ** 3 - c * (z - 1) ** 3
    lo, hi = 1.0, 1000.0
    for _ in range(200):
        z = (lo + hi) / 2
        lo, hi = (z, hi) if f(z) > 0 else (lo, z)
    return -(1 + c) / (1 - c) / lo
