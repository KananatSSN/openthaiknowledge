"""ข้อ 1 — 4 11/15. The answer is the option number.

``check`` compares by multiplying across; o lists the fractions."""
from fractions import Fraction

PARAMS = {'o': [(49, 11), (50, 13), (48, 12), (45, 11), (71, 15)]}
ANSWER = 5
VARIANTS = [{'o': [(50, 13), (48, 12), (45, 11), (71, 15), (49, 11)]}]


def solve(o=[(49, 11), (50, 13), (48, 12), (45, 11), (71, 15)]):
    x = [Fraction(*p) for p in o]
    return x.index(max(x)) + 1


def check(o=[(49, 11), (50, 13), (48, 12), (45, 11), (71, 15)]):
    best = 0
    for k in range(1, len(o)):
        if o[k][0] * o[best][1] > o[best][0] * o[k][1]:
            best = k
    return best + 1

