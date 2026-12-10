"""ข้อ 14 — the old songs are 60% of the new playlist, and 65% of them are Thai pop: 39%.

The answer is the percentage. ``check`` uses 100 old songs."""

from fractions import Fraction

PARAMS = {'thai': 65, 'new': 40}
ANSWER = 39
VARIANTS = [{'new': 20}, {'thai': 70}, {'thai': 45, 'new': 60}]


def solve(thai=65, new=40):
    v = Fraction(thai * (100 - new), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(thai=65, new=40):
    old = 100
    total = old * 100 / (100 - new)
    v = 100 * (old * thai / 100) / total
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
