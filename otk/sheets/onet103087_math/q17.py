"""ข้อ 17 — 750 m take 15 minutes, and 15 minutes for the fruit: 30.

``check`` adds the times of the parts; b is the 15 minutes at the market."""
from fractions import Fraction

PARAMS = {'b': 15}
ANSWER = 30
VARIANTS = [{'b': 25}]


def solve(b=15):
    return 750 * 20 // 1000 + b


def check(b=15):
    return float(sum(Fraction(m, 50) for m in (350, 150, 250)) + b)

