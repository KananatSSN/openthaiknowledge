"""ข้อ 7 — 24 : 56 = 3 : 7, not 3 : 8 (option 3); the others equal 3 : 8.

The answer is the option not equal to the target. ``solve`` compares fractions; ``check`` cross-multiplies."""

from fractions import Fraction

PARAMS = {'target': (3, 8), 'options': ((6, 16), (15, 40), (24, 56), (45, 120))}
ANSWER = 3
VARIANTS = [{'options': ((24, 56), (6, 16), (15, 40), (45, 120))}, {'options': ((6, 16), (15, 40), (45, 120), (24, 56))}, {'target': (3, 7), 'options': ((6, 16), (21, 49), (24, 56), (9, 21))}]


def solve(target=(3, 8), options=((6, 16), (15, 40), (24, 56), (45, 120))):
    t = Fraction(*target)
    hits = [k for k, (a, b) in enumerate(options, 1) if Fraction(a, b) != t]
    assert len(hits) == 1
    return hits[0]


def check(target=(3, 8), options=((6, 16), (15, 40), (24, 56), (45, 120))):
    hits = [k for k, (a, b) in enumerate(options, 1) if a * target[1] != b * target[0]]
    return hits[0] if len(hits) == 1 else None
