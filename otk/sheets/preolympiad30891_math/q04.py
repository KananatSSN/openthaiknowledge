"""ข้อ 4 — With a = 2k: k + 1, k + ½, 3k + 2 and k + 1, so only a/2 + 1/2 is never an integer.

Each option is pa/2 + q/2, listed as (p, q). ``check`` evaluates even values of a."""
from fractions import Fraction

PARAMS = {'forms': ((1, 2), (1, 1), (3, 4), (1, 2))}
ANSWER = 'ข'
VARIANTS = [{'forms': ((1, 3), (1, 2), (5, 4), (3, 6))}, {'forms': ((3, 2), (1, 4), (3, 5), (1, 8))},
            {'forms': ((1, 0), (7, 2), (1, 2), (5, 9))}]


def solve(forms=((1, 2), (1, 1), (3, 4), (1, 2))):
    return next(k for k, (p, q) in zip('กขคง', forms) if q % 2)


def check(forms=((1, 2), (1, 1), (3, 4), (1, 2))):
    return next(k for k, (p, q) in zip('กขคง', forms)
                if all(Fraction(p * a + q, 2).denominator == 2 for a in range(-20, 21, 2)))
