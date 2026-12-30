"""ข้อ 11 — 180 of 500 litres.

``check`` compares two days of water; f is the number of flushes a day."""
from fractions import Fraction

PARAMS = {'f': 12}
ANSWER = 36
VARIANTS = [{'f': 32}]


def solve(f=12):
    before = 15 * f + 160 + 4 * 40
    saved = 5 * f + 80 + 4 * 10
    return Fraction(saved, before) * 100


def check(f=12):
    old = 2 * (15 * f + 160 + 4 * 2 * 20)
    new = 2 * 10 * f + 160 + 2 * 4 * 2 * 15
    return round(100 - 100 * new / old, 9)

