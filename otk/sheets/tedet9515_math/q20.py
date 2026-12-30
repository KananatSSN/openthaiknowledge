"""ข้อ 20 — 38 + 46 against 34 + 42. The answer is the option number.

``check`` computes the lengths from the heights; b is the 54."""
from fractions import Fraction

PARAMS = {'b': 54}
ANSWER = 3
VARIANTS = [{'b': 48}]


def solve(b=54):
    d = Fraction(b - 30, 3)                  # 1/3 + 2/3 against 1/6 + 3/6 of the growth
    return {4: 1, 6: 2, 8: 3}[d]


def check(b=54):
    def middle(gaps):
        h, out = 0, []
        for g in gaps[:-1]:
            h += g
            out.append(30 + Fraction((b - 30) * h, sum(gaps)))
        return sum(out)
    return {4: 1, 6: 2, 8: 3, -6: 4, -8: 5}[middle((1, 1, 1)) - middle((1, 2, 3))]

