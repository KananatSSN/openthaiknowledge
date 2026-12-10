"""ข้อ 6 — 25 : 35 = 5 : 7 (option 4).

The answer is the option equal to the target. ``solve`` compares fractions; ``check`` cross-multiplies."""

from fractions import Fraction

PARAMS = {'target': (25, 35), 'options': ((2, 4), (3, 5), (4, 5), (5, 7))}
ANSWER = 4
VARIANTS = [{'options': ((5, 7), (2, 4), (3, 5), (4, 5))}, {'target': (12, 20), 'options': ((2, 4), (3, 5), (4, 5), (5, 7))}, {'target': (16, 20), 'options': ((2, 4), (3, 5), (4, 5), (5, 7))}]


def solve(target=(25, 35), options=((2, 4), (3, 5), (4, 5), (5, 7))):
    t = Fraction(*target)
    hits = [k for k, (a, b) in enumerate(options, 1) if Fraction(a, b) == t]
    assert len(hits) == 1
    return hits[0]


def check(target=(25, 35), options=((2, 4), (3, 5), (4, 5), (5, 7))):
    hits = [k for k, (a, b) in enumerate(options, 1) if a * target[1] == b * target[0]]
    return hits[0] if len(hits) == 1 else None
