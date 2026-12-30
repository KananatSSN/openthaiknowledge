"""ข้อ 24 — 126π at 12π a minute and 18π at 4π a minute: 10.5 + 4.5.

``check`` empties the cone in small steps; r is the 2 of 2π."""
from fractions import Fraction

PARAMS = {'r': 2}
ANSWER = 15
VARIANTS = [{'r': 3}]


def solve(r=2):
    return Fraction(126, 6 * r) + Fraction(18, 2 * r)


def check(r=2):
    n, t = 1200, 0.0
    for k in range(n):
        h = 12 * (k + 0.5) / n
        t += (h / 2) ** 2 * 12 / n / (2 * r + (4 * r if h > 6 else 0))
    return round(t, 4)

