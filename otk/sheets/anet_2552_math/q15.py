"""ข้อ 15 — A + Aᵗ is singular when a³ + b³ + c³ = 3abc, so abc = ⅓, det A = abc/8 = 1/24 and det A⁻¹ = 24.

``s`` is the 1. ``check`` uses a = b = u, c = −2u, for which A + Aᵗ is singular."""
from fractions import Fraction

PARAMS = {'s': 1}
ANSWER = 24
VARIANTS = [{'s': 2}, {'s': -3}, {'s': 48}]


def solve(s):
    return Fraction(24, s)


def check(s):
    u = (abs(s) / 6) ** (1 / 3) * (-1 if s > 0 else 1)
    a, b, c = u, u, -2 * u
    assert abs(a ** 3 + b ** 3 + c ** 3 - s) < 1e-9
    assert abs(a * (c * b - a * a) - b * (b * b - a * c) + c * (b * a - c * c)) < 1e-9
    return 1 / (a / 2 * c / 2 * b / 2)
