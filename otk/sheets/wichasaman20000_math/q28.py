"""ข้อ 28 — all different: 6 · 5 · 4 = 120 of 216 outcomes, 5/9.

The answer is P(k dice show k different faces). ``check`` lists every outcome."""

from fractions import Fraction
from itertools import product

PARAMS = {'k': 3, 'faces': 6}
ANSWER = Fraction(5, 9)
VARIANTS = [{'k': 2}, {'k': 4}, {'k': 3, 'faces': 4}]


def solve(k=3, faces=6):
    p = 1
    for i in range(k):
        p *= faces - i
    return Fraction(p, faces ** k)


def check(k=3, faces=6):
    outs = list(product(range(faces), repeat=k))
    return Fraction(sum(1 for o in outs if len(set(o)) == k), len(outs))
