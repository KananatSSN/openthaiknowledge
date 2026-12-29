"""ข้อ 36 — 12,000 · 1.05² = 13,230, and 13,230 · 100/98.

``check`` raises the pay year by year."""
from fractions import Fraction as F

PARAMS = {'pay': 12000, 'cpi': 98, 'rise': 5}
ANSWER = 13500
VARIANTS = [{'cpi': 105}, {'pay': 14000}]


def solve(pay=12000, cpi=98, rise=5):
    return pay * F(100 + rise, 100) ** 2 * 100 / cpi


def check(pay=12000, cpi=98, rise=5):
    for _ in range(2):
        pay += F(pay * rise, 100)
    return pay / F(cpi, 100)
