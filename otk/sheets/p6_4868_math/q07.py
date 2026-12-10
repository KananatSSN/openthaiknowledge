"""ข้อ 7 — 24 : 52 = 6 : 13 (option 2).

The answer is the option equal to the target ratio. ``solve`` compares fractions; ``check`` cross-multiplies."""

from fractions import Fraction

PARAMS = {'target': (6, 13), 'options': ((30, 75), (24, 52), (18, 38), (12, 36))}
ANSWER = 2
VARIANTS = [{'options': ((24, 52), (30, 75), (18, 38), (12, 36))}, {'target': (2, 5), 'options': ((24, 52), (30, 75), (18, 38), (12, 36))}, {'target': (1, 3), 'options': ((30, 75), (24, 52), (18, 38), (12, 36))}]


def solve(target=(6, 13), options=((30, 75), (24, 52), (18, 38), (12, 36))):
    t = Fraction(*target)
    hits = [k for k, (a, b) in enumerate(options, 1) if Fraction(a, b) == t]
    assert len(hits) == 1
    return hits[0]


def check(target=(6, 13), options=((30, 75), (24, 52), (18, 38), (12, 36))):
    hits = [k for k, (a, b) in enumerate(options, 1) if a * target[1] == b * target[0]]
    return hits[0] if len(hits) == 1 else None
