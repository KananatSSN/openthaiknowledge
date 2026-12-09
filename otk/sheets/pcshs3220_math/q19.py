"""ข้อ 19 — 300 pairs add 300 pups (900 seals) and 30% die: 630 at the end of the year.

The answer is the number of seals. ``check`` follows each pair."""

from fractions import Fraction

PARAMS = {'start': 600, 'die': 30}
ANSWER = 630
VARIANTS = [{'die': 20}, {'start': 800}, {'start': 1000, 'die': 40}]


def solve(start=600, die=30):
    v = Fraction(start * 3, 2) * (100 - die) / 100
    return int(v) if v.denominator == 1 else float(v)


def check(start=600, die=30):
    pairs = start // 2
    seals = [1] * start + [1] * pairs
    v = Fraction(len(seals) * (100 - die), 100)
    return int(v) if v.denominator == 1 else float(v)
