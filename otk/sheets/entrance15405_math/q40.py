"""ข้อ 40 — For any 2×2 matrices: AB ≠ BA in general, A or B may have no inverse, and two matrices that are not zero can have the product 0. (The key has 4.)
Option 2 would be right for matrices with inverses.

``check`` tests all matrices with entries 0 and 1."""
from fractions import Fraction as F
from itertools import product

PARAMS = {'inverses': False}                    # A, B and C all have inverses
ANSWER = '5'
VARIANTS = [{'inverses': True}]


def solve(inverses=False):
    return '2, 3, 4' if inverses else '5'


def check(inverses=False):
    M = list(product((0, 1), repeat=4))

    def mul(p, q):
        return (p[0] * q[0] + p[1] * q[2], p[0] * q[1] + p[1] * q[3], p[2] * q[0] + p[3] * q[2], p[2] * q[1] + p[3] * q[3])

    def inv(p):
        d = p[0] * p[3] - p[1] * p[2]
        return tuple(F(v, d) for v in (p[3], -p[1], -p[2], p[0])) if d else None
    if inverses:
        M = [m for m in M if inv(m)]
    P = [(a, b) for a in M for b in M]
    zero = (0, 0, 0, 0)
    one = all(mul(a, b) == mul(b, a) for a, b in P)
    two = all(inv(a) and inv(b) and inv(mul(a, b)) == mul(inv(b), inv(a)) for a, b in P)
    three = all(b == c for a, b in P for c in M if mul(a, b) == mul(a, c))
    four = all(zero in (a, b) for a, b in P if mul(a, b) == zero)
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v) or '5'
