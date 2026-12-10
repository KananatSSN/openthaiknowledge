"""ข้อ 4 — 6 : 2 = 12 : 4 (option 2).

The answer is the option equal to the target ratio. ``solve`` compares fractions; ``check`` cross-multiplies."""

from fractions import Fraction

PARAMS = {'target': (12, 4), 'options': ((4, 12), (6, 2), (2, 6), (3, 2))}
ANSWER = 2
VARIANTS = [{'options': ((6, 2), (4, 12), (2, 6), (3, 2))}, {'options': ((4, 12), (2, 6), (3, 2), (6, 2))}, {'target': (4, 12), 'options': ((6, 2), (2, 6), (3, 2), (12, 4))}]


def solve(target=(12, 4), options=((4, 12), (6, 2), (2, 6), (3, 2))):
    t = Fraction(*target)
    hits = [k for k, (a, b) in enumerate(options, 1) if Fraction(a, b) == t]
    assert len(hits) == 1
    return hits[0]


def check(target=(12, 4), options=((4, 12), (6, 2), (2, 6), (3, 2))):
    hits = [k for k, (a, b) in enumerate(options, 1) if a * target[1] == b * target[0]]
    return hits[0] if len(hits) == 1 else None
