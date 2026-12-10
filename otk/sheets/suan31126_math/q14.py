"""ข้อ 14 — 7/15 ≈ 0.467 < 59/125 = 0.472 < 103/200 = 0.515 < 13/25 = 0.52 (option 2).

The answer is the option in increasing order. ``check`` cross-multiplies."""

from fractions import Fraction

PARAMS = {'opts': (((7, 15), (13, 25), (59, 125), (103, 200)), ((7, 15), (59, 125), (103, 200), (13, 25)), ((7, 15), (103, 200), (59, 125), (13, 25)), ((59, 125), (103, 200), (7, 15), (13, 25)))}
ANSWER = 2
VARIANTS = [{'opts': (((1, 2), (2, 3)), ((2, 3), (1, 2)))}, {'opts': (((3, 4), (1, 2)), ((1, 2), (3, 4)), ((2, 3), (3, 4)))}, {'opts': (((1, 3), (1, 2), (2, 3)),)}]


def solve(opts=(((7, 15), (13, 25), (59, 125), (103, 200)), ((7, 15), (59, 125), (103, 200), (13, 25)), ((7, 15), (103, 200), (59, 125), (13, 25)), ((59, 125), (103, 200), (7, 15), (13, 25)))):
    ok = [i + 1 for i, o in enumerate(opts) if all(Fraction(*a) < Fraction(*b) for a, b in zip(o, o[1:]))]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(opts=(((7, 15), (13, 25), (59, 125), (103, 200)), ((7, 15), (59, 125), (103, 200), (13, 25)), ((7, 15), (103, 200), (59, 125), (13, 25)), ((59, 125), (103, 200), (7, 15), (13, 25)))):
    ok = [i + 1 for i, o in enumerate(opts) if all(a[0] * b[1] < b[0] * a[1] for a, b in zip(o, o[1:]))]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
