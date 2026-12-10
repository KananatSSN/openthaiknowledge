"""ข้อ 2 — only 2/9, 5/13, 11/15, 13/21 are all proper (numerator < denominator) (option 3).

The answer is the 1-based option that lists only proper fractions. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

from fractions import Fraction

PARAMS = {'opts': [[(7, 9), (2, 10), (10, 12), (15, 7)], [(8, 11), (15, 20), (18, 8), (21, 13)], [(2, 9), (5, 13), (11, 15), (13, 21)], [(4, 14), (13, 13), (48, 20), (29, 14)]]}
ANSWER = 3
VARIANTS = [{'opts': [[(8, 11), (15, 20), (18, 8), (21, 13)], [(2, 9), (5, 13), (11, 15), (13, 21)], [(4, 14), (13, 13), (48, 20), (29, 14)], [(7, 9), (2, 10), (10, 12), (15, 7)]]}, {'opts': [[(7, 9), (2, 10), (10, 12), (5, 7)], [(8, 11), (15, 20), (18, 8), (21, 13)], [(2, 9), (5, 13), (11, 15), (23, 21)], [(4, 14), (13, 13), (48, 20), (29, 14)]]}, {'opts': [[(4, 14), (13, 13), (48, 20), (29, 14)], [(7, 9), (2, 10), (10, 12), (15, 7)], [(8, 11), (15, 20), (18, 8), (21, 13)], [(2, 9), (5, 13), (11, 15), (13, 21)]]}]


def solve(opts=[[(7, 9), (2, 10), (10, 12), (15, 7)], [(8, 11), (15, 20), (18, 8), (21, 13)], [(2, 9), (5, 13), (11, 15), (13, 21)], [(4, 14), (13, 13), (48, 20), (29, 14)]]):
    ok = [i + 1 for i, o in enumerate(opts) if all(a < b for a, b in o)]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[(7, 9), (2, 10), (10, 12), (15, 7)], [(8, 11), (15, 20), (18, 8), (21, 13)], [(2, 9), (5, 13), (11, 15), (13, 21)], [(4, 14), (13, 13), (48, 20), (29, 14)]]):
    ok = []
    for i, o in enumerate(opts):
        if max(Fraction(a, b) for a, b in o) < 1:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
