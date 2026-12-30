"""ข้อ 26 — AP : PD = (2 + 4) : 3. The answer is the option number.

``check`` places the point P; o lists the options."""
from fractions import Fraction

PARAMS = {'o': ((2, 1), (3, 1), (2, 3), (1, 2), (3, 2))}
ANSWER = 1
VARIANTS = [{'o': ((2, 3), (3, 1), (2, 1), (1, 2), (3, 2))}]


def solve(o=((2, 1), (3, 1), (2, 3), (1, 2), (3, 2))):
    r = Fraction(2 + 4, 3)
    return o.index((r.numerator, r.denominator)) + 1


def check(o=((2, 1), (3, 1), (2, 3), (1, 2), (3, 2))):
    # B = (0, 0), C = (9, 0), A = (0, 9); the heights of P give its coordinates
    x, y = Fraction(9 * 2, 9), Fraction(9 * 3, 9)
    assert (9 * x, 9 * y, 81 - 9 * x - 9 * y) == (18, 27, 36)
    k = 9 / (9 - y)                             # A + k(P − A) lies on BC
    return next(i for i, (p, q) in enumerate(o, 1) if Fraction(p, q) == 1 / (k - 1))

