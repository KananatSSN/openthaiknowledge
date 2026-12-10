"""ข้อ 2 — 35 : 40 = 7 : 8 (option 1).

The answer is the option equal to the target ratio. ``solve`` compares fractions; ``check`` cross-multiplies."""

from fractions import Fraction

PARAMS = {'target': (7, 8), 'options': ((35, 40), (40, 35), (8, 7), (1, 15))}
ANSWER = 1
VARIANTS = [{'options': ((40, 35), (35, 40), (8, 7), (1, 15))}, {'options': ((8, 7), (1, 15), (40, 35), (35, 40))}, {'target': (8, 7), 'options': ((35, 40), (7, 8), (40, 35), (1, 15))}]


def solve(target=(7, 8), options=((35, 40), (40, 35), (8, 7), (1, 15))):
    t = Fraction(*target)
    hits = [k for k, (a, b) in enumerate(options, 1) if Fraction(a, b) == t]
    assert len(hits) == 1
    return hits[0]


def check(target=(7, 8), options=((35, 40), (40, 35), (8, 7), (1, 15))):
    hits = [k for k, (a, b) in enumerate(options, 1) if a * target[1] == b * target[0]]
    return hits[0] if len(hits) == 1 else None
