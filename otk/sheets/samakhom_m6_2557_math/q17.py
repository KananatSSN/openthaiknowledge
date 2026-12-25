"""ข้อ 17 — x + y = 6 with a gap of at least 6: 0 and 6 give (4 + 1 + 9 + 16 + 4)/5 = 6.8.

``gap`` is the 6. ``check`` tries x in tenths."""
from fractions import Fraction

PARAMS = {'gap': 6}
ANSWER = Fraction(34, 5)
VARIANTS = [{'gap': 0}, {'gap': 2}, {'gap': 9}]


def solve(gap):
    # around 4, x and y add 2 + gap²/2
    return (14 + 2 + Fraction(gap * gap, 2)) / 5


def check(gap):
    best = None
    for k in range(-200, 201):
        x = Fraction(k, 10)
        data = (2, 5, 7, x, 6 - x)
        if abs(2 * x - 6) >= gap:
            v = sum(d * d for d in data) / 5 - (sum(data) / 5) ** 2
            best = v if best is None else min(best, v)
    return best
