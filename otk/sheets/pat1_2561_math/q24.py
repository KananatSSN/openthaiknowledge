"""ข้อ 24 — ar + ar³ = 60 and ar² = 18 give r + 1/r = 10/3; r = 3 (r = 1/3 leaves the whole numbers).
S₈/S₄ + S₄/S₂ = (r⁴ + 1) + (r² + 1) = 92.

``check`` tries whole a and r and adds the terms."""
from fractions import Fraction
from math import isqrt

PARAMS = {'pair': 60, 'third': 18}
ANSWER = 92
VARIANTS = [{'pair': 30, 'third': 12}, {'pair': 68, 'third': 16}, {'pair': 50, 'third': 20}]


def solve(pair, third):
    s = Fraction(pair, third)                          # r + 1/r
    d = s * s - 4
    root = Fraction(isqrt(d.numerator), isqrt(d.denominator))
    if root * root != d:
        return None
    r = (s + root) / 2
    return (r ** 4 + 1) + (r ** 2 + 1)


def check(pair, third):
    found = []
    for r in range(1, 50):
        for a in range(1, 200):
            if a * r + a * r ** 3 == pair and a * r * r == third:
                S = lambda n: sum(a * r ** k for k in range(n))
                found.append(Fraction(S(8), S(4)) + Fraction(S(4), S(2)))
    return found[0] if len(found) == 1 else None
