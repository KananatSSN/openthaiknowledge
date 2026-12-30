"""ข้อ 25 — 3 □ = 4 △.

``check`` tries weights; n is the 3 boxes."""
from fractions import Fraction
from itertools import product

PARAMS = {'n': 3}
ANSWER = 4
VARIANTS = [{'n': 6}]


def solve(n=3):
    # 2t + c = 2s and c + s = 2t give 3s = 4t
    s = Fraction(4, 3)
    return n * s


def check(n=3):
    for t, s, c in product(range(1, 30), repeat=3):
        if 2 * t + c == 2 * s and c + s == 2 * t and n * s % t == 0:
            return n * s // t
    return None

