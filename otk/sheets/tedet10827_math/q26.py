"""ข้อ 26 — 4⁸ = 2¹⁶ and 1 : 8 = 2⁻³. The answer is the option number.

``check`` computes all results; o lists the powers of 2."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'o': (13, 12, 11, 10, 9)}
ANSWER = 1
VARIANTS = [{'o': (12, 13, 11, 10, 9)}]


def solve(o=(13, 12, 11, 10, 9)):
    e = {1: 0, 2: 1, 4: 2, 8: 3}
    pairs = [(a, b) for a in e for b in e if a != b]
    big = max(max(e[a] * b, e[a] + e[b], e[a] - e[b]) for a, b in pairs)
    small = min(min(e[a] * b, e[a] + e[b], e[a] - e[b]) for a, b in pairs)
    return o.index(big + small) + 1


def check(o=(13, 12, 11, 10, 9)):
    made = set()
    for a, b in permutations((1, 2, 4, 8), 2):
        made |= {Fraction(a ** b), Fraction(a * b), Fraction(a, b)}
    v = max(made) * min(made)
    return next(k for k, n in enumerate(o, 1) if v == 2 ** n)

