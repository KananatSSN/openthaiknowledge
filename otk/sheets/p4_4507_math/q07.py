"""ข้อ 7 — 15/18 is the proper fraction; 18/16 and 28/24 are improper and 2 6/9 is a mixed number (option 1).

The answer is the 1-based option that is a proper fraction (each option is (whole, numerator, denominator)). ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

from fractions import Fraction

PARAMS = {'opts': [(0, 15, 18), (0, 18, 16), (2, 6, 9), (0, 28, 24)]}
ANSWER = 1
VARIANTS = [{'opts': [(0, 18, 16), (2, 6, 9), (0, 28, 24), (0, 15, 18)]}, {'opts': [(0, 15, 12), (0, 18, 16), (0, 6, 9), (0, 28, 24)]}, {'opts': [(1, 1, 2), (0, 18, 16), (2, 6, 9), (0, 23, 24)]}]


def solve(opts=[(0, 15, 18), (0, 18, 16), (2, 6, 9), (0, 28, 24)]):
    ok = [i + 1 for i, o in enumerate(opts) if o[0] == 0 and o[1] < o[2]]
    return ok[0] if len(ok) == 1 else None


def check(opts=[(0, 15, 18), (0, 18, 16), (2, 6, 9), (0, 28, 24)]):
    ok = []
    for i, o in enumerate(opts):
        if Fraction(o[0] * o[2] + o[1], o[2]) < 1:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
