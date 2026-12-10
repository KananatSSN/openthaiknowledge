"""ข้อ 28 — 0.6 L of salt in a 10% solution makes 6 L: add 4 L of water.

The answer is the water in litres. ``check`` adds water in tenths of a litre."""

from fractions import Fraction

PARAMS = {'pct': 30, 'vol': 2, 'target': 10}
ANSWER = 4
VARIANTS = [{'target': 15}, {'vol': 5}, {'pct': 40, 'target': 25}]


def solve(pct=30, vol=2, target=10):
    v = Fraction(pct * vol, target) - vol
    return int(v) if v.denominator == 1 else float(v)


def check(pct=30, vol=2, target=10):
    w = 0
    while pct * vol * 10 > target * (vol * 10 + w):
        w += 1
    v = w / 10
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
