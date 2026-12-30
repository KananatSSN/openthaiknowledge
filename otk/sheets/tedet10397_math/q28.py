"""ข้อ 28 — 75 and 60 seconds.

``check`` fills both with the same time; d is the difference in seconds."""
from fractions import Fraction

PARAMS = {'d': 15}
ANSWER = 9
VARIANTS = [{'d': 20}]


def solve(d=15):
    # seconds for a millilitre: 1/120 and 1/150
    return d / (Fraction(1, 120) - Fraction(1, 150)) / 1000


def check(d=15):
    # when the second is full, the first still needs d seconds
    t = next(t for t in range(1, 9999) if 150 * t == 120 * (t + d))
    return 150 * t / 1000

