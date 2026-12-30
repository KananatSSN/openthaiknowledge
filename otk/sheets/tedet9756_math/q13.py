"""ข้อ 13 — A/2 = B/5. The answer is the option number.

``check`` drinks from glasses of each ratio; o lists the options."""
from fractions import Fraction

PARAMS = {'o': ((2, 3), (1, 2), (2, 5), (3, 4), (4, 7))}
ANSWER = 3
VARIANTS = [{'o': ((2, 5), (1, 2), (2, 3), (3, 4), (4, 7))}]


def solve(o=((2, 3), (1, 2), (2, 5), (3, 4), (4, 7))):
    r = (Fraction(2, 5) - Fraction(1, 5)) / (Fraction(2, 3) - Fraction(1, 6))
    return o.index((r.numerator, r.denominator)) + 1


def check(o=((2, 3), (1, 2), (2, 5), (3, 4), (4, 7))):
    ok = [k for k, (a, b) in enumerate(o, 1) if Fraction(2 * a, 3) - Fraction(a, 6) == Fraction(40 * b, 100) - Fraction(b, 5)]
    return ok[0] if len(ok) == 1 else None

