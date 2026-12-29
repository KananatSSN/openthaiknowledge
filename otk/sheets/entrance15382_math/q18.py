"""ข้อ 18 — h(x) = (x − 3)/2: g ∘ h = x − 3 and h ∘ g = x − 3/2.

``check`` puts numbers in, finding h by search."""
from fractions import Fraction as F

PARAMS = {'c': 3}
ANSWER = '4'
VARIANTS = [{'c': -3}]
_O = ((3, F(-3, 2)), (F(-3, 2), -3), (-3, F(3, 2)), (-3, F(-3, 2)))


def solve(c=3):
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == (-c, F(-c, 2))) or 'ไม่มี'


def check(c=3):
    def h(v):
        return next(F(k, 2) for k in range(-200, 201) if 2 * F(k, 2) + c == v)
    return ', '.join(str(i) for i, (p, q) in enumerate(_O, 1)
                     if all(2 * h(F(x)) == x + p and h(F(2 * x)) == x + q for x in (0, 1, 5))) or 'ไม่มี'
