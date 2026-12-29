"""ข้อ 24 — P(white) = 4P(black) and they add to 1, so P(black) = 1/5 = 0.20.

``check`` looks for box contents with that property."""
from fractions import Fraction

PARAMS = {'times': 4}
ANSWER = Fraction(1, 5)
VARIANTS = [{'times': 3}, {'times': 9}, {'times': 1}]


def solve(times=4):
    return Fraction(1, times + 1)


def check(times=4):
    found = {Fraction(b, w + b) for b in range(1, 13) for w in range(1, 150)
             if Fraction(w, w + b) == times * Fraction(b, w + b)}
    assert len(found) == 1
    return found.pop()
