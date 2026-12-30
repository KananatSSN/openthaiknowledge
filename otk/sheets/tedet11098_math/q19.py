"""ข้อ 19 — (30 · 80 + 20 · 40 + 30 · 20) · 50 = 190,000 cm³.

``check`` fills the vessel layer by layer; t is the 10 minutes."""
from fractions import Fraction

PARAMS = {'t': 10}
ANSWER = 19
VARIANTS = [{'t': 5}]


def solve(t=10):
    return Fraction((30 * 80 + 20 * 40 + 30 * 20) * 50, 1000 * t)


def check(t=10):
    cm3 = 0
    for z in range(80):
        width = 80 if z < 20 else 80 - 30 if z < 20 + 20 else 80 - 30 - 20
        cm3 += width * 50
    return Fraction(cm3, 1000) / t

