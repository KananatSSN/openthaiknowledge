"""ข้อ 10 — 6/12 = 18/36 is the true comparison (option 2).

The answer is the 1-based option that is a true comparison. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

from fractions import Fraction

PARAMS = {'opts': [((3, 5), '>', (7, 10)), ((6, 12), '==', (18, 36)), ((9, 12), '>', (3, 4)), ((40, 5), '<', (20, 5))]}
ANSWER = 2
VARIANTS = [{'opts': [((6, 12), '==', (18, 36)), ((9, 12), '>', (3, 4)), ((40, 5), '<', (20, 5)), ((3, 5), '>', (7, 10))]}, {'opts': [((3, 5), '<', (7, 10)), ((6, 12), '==', (18, 35)), ((9, 12), '>', (3, 4)), ((40, 5), '<', (20, 5))]}, {'opts': [((3, 5), '>', (7, 10)), ((6, 12), '==', (19, 36)), ((9, 12), '>', (3, 4)), ((40, 5), '>', (20, 5))]}]


def solve(opts=[((3, 5), '>', (7, 10)), ((6, 12), '==', (18, 36)), ((9, 12), '>', (3, 4)), ((40, 5), '<', (20, 5))]):
    ok = [i + 1 for i, o in enumerate(opts) if {"<": Fraction(*o[0]) < Fraction(*o[2]), ">": Fraction(*o[0]) > Fraction(*o[2]), "==": Fraction(*o[0]) == Fraction(*o[2])}[o[1]]]
    return ok[0] if len(ok) == 1 else None


def check(opts=[((3, 5), '>', (7, 10)), ((6, 12), '==', (18, 36)), ((9, 12), '>', (3, 4)), ((40, 5), '<', (20, 5))]):
    ok = []
    for i, o in enumerate(opts):
        if (o[0][0] * o[2][1] - o[2][0] * o[0][1]) * {"<": -1, ">": 1, "==": 0}[o[1]] > 0 or (o[1] == "==" and o[0][0] * o[2][1] == o[2][0] * o[0][1]):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
