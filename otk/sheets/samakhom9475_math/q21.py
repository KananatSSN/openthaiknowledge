"""ข้อ 21 — Coefficient 0 means all data are equal; Q₃ − Q₁ = 2 and Q₃ + Q₁ = 6 give the quartiles 2 and 4: both hold.

``check`` recovers the quartiles by a search; c is the coefficient in statement 2."""
from fractions import Fraction

PARAMS = {'c': 1 / 3}
ANSWER = '1, 2'
VARIANTS = [{'c': 1 / 4}]


def solve(c=1 / 3):
    # Q₁ + Q₃ = 2/c
    return '1, 2' if abs(2 / c - 6) < 1e-9 else '1'


def check(c=1 / 3):
    c = Fraction(c).limit_denominator(50)
    # (max − min)/(max + min) = 0 among short positive data sets
    sets = [(a, b, d) for a in range(1, 6) for b in range(1, 6) for d in range(1, 6)]
    one = all(Fraction(sum(s), 3) == Fraction(max(s) + min(s), 2) for s in sets if max(s) == min(s))
    pairs = [(Fraction(k, 4), Fraction(k, 4) + 2) for k in range(1, 100) if 2 / (Fraction(k, 2) + 2) == c]
    assert len(pairs) == 1
    return ', '.join(k for k, ok in (('1', one), ('2', pairs[0] == (2, 4))) if ok)
