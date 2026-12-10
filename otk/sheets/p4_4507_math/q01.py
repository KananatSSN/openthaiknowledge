"""ข้อ 1 — only 3/3, 12/5, 21/13, 41/30 are all improper (numerator ≥ denominator) (option 2).

The answer is the 1-based option that lists only improper fractions. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

from fractions import Fraction

PARAMS = {'opts': [[(10, 3), (5, 8), (19, 7), (6, 11)], [(3, 3), (12, 5), (21, 13), (41, 30)], [(7, 9), (21, 12), (2, 3), (40, 5)], [(14, 9), (8, 17), (15, 12), (7, 10)]]}
ANSWER = 2
VARIANTS = [{'opts': [[(3, 3), (12, 5), (21, 13), (41, 30)], [(7, 9), (21, 12), (2, 3), (40, 5)], [(14, 9), (8, 17), (15, 12), (7, 10)], [(10, 3), (5, 8), (19, 7), (6, 11)]]}, {'opts': [[(10, 3), (5, 8), (19, 7), (6, 11)], [(3, 3), (12, 5), (2, 13), (41, 30)], [(7, 9), (21, 12), (2, 3), (40, 5)], [(14, 9), (18, 17), (15, 12), (17, 10)]]}, {'opts': [[(7, 9), (21, 12), (2, 3), (40, 5)], [(14, 9), (8, 17), (15, 12), (7, 10)], [(10, 3), (5, 8), (19, 7), (6, 11)], [(3, 3), (12, 5), (21, 13), (41, 30)]]}]


def solve(opts=[[(10, 3), (5, 8), (19, 7), (6, 11)], [(3, 3), (12, 5), (21, 13), (41, 30)], [(7, 9), (21, 12), (2, 3), (40, 5)], [(14, 9), (8, 17), (15, 12), (7, 10)]]):
    ok = [i + 1 for i, o in enumerate(opts) if all(a >= b for a, b in o)]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[(10, 3), (5, 8), (19, 7), (6, 11)], [(3, 3), (12, 5), (21, 13), (41, 30)], [(7, 9), (21, 12), (2, 3), (40, 5)], [(14, 9), (8, 17), (15, 12), (7, 10)]]):
    ok = []
    for i, o in enumerate(opts):
        if min(Fraction(a, b) for a, b in o) >= 1:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
