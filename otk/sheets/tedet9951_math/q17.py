"""ข้อ 17 — 150 g each.

``check`` tries the weight of a tomato; w is the weight in grams."""
from fractions import Fraction

PARAMS = {'w': 5400}
ANSWER = 750
VARIANTS = [{'w': 7200}]


def solve(w=5400):
    # in tomatoes: an apple 2, a pear 4
    return 5 * Fraction(w, 6 * 2 + 6 * 4)


def check(w=5400):
    for t in range(1, 1000):
        apple = 10 * t / 5
        pear = 4 * apple / 2
        if 6 * apple + 6 * pear == w:
            return 5 * t
    return None

