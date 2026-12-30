"""ข้อ 24 — C is 2 kg and B is 4.5 kg.

``check`` tries the weight of C in steps of 100 g; w is the whole weight in grams."""
from fractions import Fraction

PARAMS = {'w': 12500}
ANSWER = 6
VARIANTS = [{'w': 17500}]


def solve(w=12500):
    c = Fraction(w - 500 - 500 - 1500, 5)
    return (2 * c + 500 + 1500) / 1000


def check(w=12500):
    for c in range(0, w, 100):
        b = 2 * c + 500
        if b + 1500 + b + c == w:
            return (b + 1500) / 1000
    return None

