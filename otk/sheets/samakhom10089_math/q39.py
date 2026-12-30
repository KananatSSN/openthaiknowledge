"""ข้อ 39 — The sums differ by a₃ − a₂ and a₂ − a₁, which are equal; squares of a geometric sequence have ratio r²: both hold.

``check`` tries many sequences; shift adds a constant to the squares in (2)."""
from fractions import Fraction

PARAMS = {'shift': 0}
ANSWER = '1, 2'
VARIANTS = [{'shift': 1}]


def solve(shift=0):
    # 1, 4, 16 becomes 2, 5, 17, which is not geometric
    return '1, 2' if shift == 0 else '1'


def check(shift=0):
    one = two = True
    for a in range(-5, 6):
        for d in range(-5, 6):
            x, y, z = a, a + d, a + 2 * d
            one &= (x + z) - (x + y) == (y + z) - (x + z)
            if a and d:
                r = Fraction(d, 3)
                p, q, s = ((a * r ** k) ** 2 + shift for k in range(3))
                two &= q * q == p * s
    return ', '.join(k for k, ok in (('1', one), ('2', two)) if ok)
