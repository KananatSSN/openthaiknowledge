"""ข้อ 7 — A small cup is 20 glasses and a large one 50.

``check`` tries both values; m is the number for mango."""
from fractions import Fraction

PARAMS = {'m': 140}
ANSWER = 460
VARIANTS = [{'m': 160}]


def solve(m=140):
    small = Fraction(60, 3)
    large = (m - 2 * small) / 2
    return 60 + m + 3 * large + 2 * small + large + small


def check(m=140):
    for a in range(1, 200):
        for b in range(1, 100):
            if 3 * b == 60 and 2 * a + 2 * b == m:
                return (2 + 3 + 1) * a + (3 + 2 + 2 + 1) * b
    return None

