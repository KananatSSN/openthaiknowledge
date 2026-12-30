"""ข้อ 18 — In the right triangle over AE and AF the side AB is the height: 1/AE² + 1/AF² = 1/AB² = 1/2025.

``check`` uses exact coordinates for several E; s is the area 2025."""
from fractions import Fraction

PARAMS = {'s': 2025}
ANSWER = 1 / 2025
VARIANTS = [{'s': 225}]


def solve(s=2025):
    return 1 / s


def check(s=2025):
    a = round(s ** 0.5)
    values = set()
    for e in (1, 7, a // 2):
        # A = (0, 0), B = (a, 0), D = (0, a), E = (e, a), F = (a, a²/e)
        values.add(Fraction(1, e * e + a * a) + 1 / (a * a + Fraction(a * a, e) ** 2))
    assert len(values) == 1
    return float(values.pop())
