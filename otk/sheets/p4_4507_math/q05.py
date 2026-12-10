"""ข้อ 5 — 4/8, 7/14 and 9/18 are all 1/2 (option 1).

The answer is the 1-based option that lists fractions that are all equal. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

from fractions import Fraction

PARAMS = {'opts': [[(4, 8), (7, 14), (9, 18)], [(5, 10), (3, 2), (5, 15)], [(12, 15), (18, 24), (20, 25)], [(3, 7), (9, 21), (12, 16)]]}
ANSWER = 1
VARIANTS = [{'opts': [[(5, 10), (3, 2), (5, 15)], [(12, 15), (18, 24), (20, 25)], [(3, 7), (9, 21), (12, 16)], [(4, 8), (7, 14), (9, 18)]]}, {'opts': [[(4, 8), (7, 14), (9, 16)], [(5, 10), (3, 2), (5, 15)], [(12, 15), (16, 20), (20, 25)], [(3, 7), (9, 21), (12, 16)]]}, {'opts': [[(3, 7), (9, 21), (12, 16)], [(5, 10), (3, 2), (5, 15)], [(12, 15), (18, 24), (20, 25)], [(4, 8), (7, 14), (9, 18)]]}]


def solve(opts=[[(4, 8), (7, 14), (9, 18)], [(5, 10), (3, 2), (5, 15)], [(12, 15), (18, 24), (20, 25)], [(3, 7), (9, 21), (12, 16)]]):
    ok = [i + 1 for i, o in enumerate(opts) if len({Fraction(a, b) for a, b in o}) == 1]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[(4, 8), (7, 14), (9, 18)], [(5, 10), (3, 2), (5, 15)], [(12, 15), (18, 24), (20, 25)], [(3, 7), (9, 21), (12, 16)]]):
    ok = []
    for i, o in enumerate(opts):
        if all(a * o[0][1] == o[0][0] * b for a, b in o):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
