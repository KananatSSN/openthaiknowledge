"""ข้อ 26 — 14, 17 and 19; at least 20 and at most 13.

``check`` tries all ages; a and b are the differences to Anwa."""
from fractions import Fraction

PARAMS = {'a': 2, 'b': 3}
ANSWER = 7
VARIANTS = [{'a': 3, 'b': 1}]


def solve(a=2, b=3):
    anwa = Fraction(50 - a + b, 3)
    adin, alan = anwa - b, anwa + a
    return (alan + 1) - (adin - 1)


def check(a=2, b=3):
    best = []
    for anwa in range(b + 2, 40):
        adin, alan = anwa - b, anwa + a
        if adin + alan + anwa == 50:
            best += [anna - alisa for anna in range(alan + 1, 60) for alisa in range(1, adin)]
    return min(best)

