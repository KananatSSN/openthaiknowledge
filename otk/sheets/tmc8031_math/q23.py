"""ข้อ 23 — a = 9, b = 5: PF₂ = b²/a = 25/9 and PF₁ = 18 − 25/9 = 137/9.

``check`` uses coordinates; b2 is the 25."""
from math import hypot, sqrt

PARAMS = {'b2': 25}
ANSWER = 137 / 9
VARIANTS = [{'b2': 36}]


def solve(b2=25):
    return 18 - b2 / 9


def check(b2=25):
    c = sqrt(81 - b2)
    y = sqrt(b2 * (1 - c * c / 81))
    return hypot(2 * c, y)
