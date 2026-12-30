"""ข้อ 16 — With L = log₂(x − 8): 2ᴸ = Lᴸ gives L = 2 or L = −2, since (−2)⁻² = 1/4 = 2⁻². So x = 12 or 8.25, sum 20.25: none of A–D.

``check`` searches L exactly among whole numbers and by sign changes for L > 0; negative = False keeps only L > 0."""
from fractions import Fraction
from math import log

PARAMS = {'negative': True}
ANSWER = 20.25
VARIANTS = [{'negative': False}]


def solve(negative=True):
    return 12 + (8.25 if negative else 0)


def check(negative=True):
    # for L < 0 the size |L| = 2 is forced, and a power of a negative number needs a whole exponent here
    whole = [L for L in range(-60, 61) if L and Fraction(L) ** L == Fraction(2) ** L and (negative or L > 0)]
    values = [k / 64 * (log(k / 64) - log(2)) for k in range(1, 4000)]
    crossings = sum(v == 0 for v in values) + sum(a * b < 0 for a, b in zip(values, values[1:]))
    assert crossings == sum(L > 0 for L in whole)
    return float(sum(8 + Fraction(2) ** L for L in whole))
