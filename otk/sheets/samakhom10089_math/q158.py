"""ข้อ 158 — (1) holds only at (0, 0), so its inverse is a function; (2) is an ellipse, with two x for one y: only statement 1.

``check`` counts the x for each y from the quadratic in x; c is the 10 in statement 2."""
from fractions import Fraction

PARAMS = {'c': 10}
ANSWER = '1'
VARIANTS = [{'c': Fraction(21, 23)}]


def solve(c=10):
    # 3x² + (1 − y)x + 2y² + 1 − c: the discriminant −23y² − 2y + 12c − 11 has the maximum 12c − 11 + 1/23
    top = 12 * Fraction(c) - 11 + Fraction(1, 23)
    return '1' if top > 0 else '1, 2'


def check(c=10):
    ys = [Fraction(k, 23) for k in range(-100, 101)]

    def single(disc):
        values = [disc(y) for y in ys]
        assert max(values) >= 0
        return max(values) == 0
    one = single(lambda y: y * y - 4 * y * y)
    two = single(lambda y: (1 - y) ** 2 - 12 * (2 * y * y + 1 - Fraction(c)))
    return ', '.join(k for k, ok in (('1', one), ('2', two)) if ok)
