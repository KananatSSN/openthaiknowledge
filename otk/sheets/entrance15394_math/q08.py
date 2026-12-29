"""ข้อ 8 — √2 + (1 − √2) = 1 proves 3; 2^(1/2) breaks 2, √2·√8 = 4 breaks 4, and 1 would make b = ab/a rational.

``check`` works with numbers r + s√2."""
from itertools import product

PARAMS = {'nonzero': True}                      # a ≠ 0 in statement 1
ANSWER = '3'
VARIANTS = [{'nonzero': False}]


def solve(nonzero=True):
    return '3' if nonzero else '1, 3'


def check(nonzero=True):
    V = range(-3, 4)
    Q = [(r, 0) for r in V if r or not nonzero]
    J = [(r, s) for r in V for s in V if s]     # irrational

    def mul(a, b):
        return a[0] * b[0] + 2 * a[1] * b[1], a[0] * b[1] + a[1] * b[0]
    one = any(mul(a, b)[1] == 0 for a, b in product(Q, J))
    two = any(p * p == 2 * q * q for p in range(1, 200) for q in range(1, 200))    # is 2^(1/2) a fraction?
    three = any(a[1] + b[1] == 0 and a[0] + b[0] != 0 for a, b in product(J, J))
    four = all(mul(a, b)[1] != 0 for a, b in product(J, J) if mul(a, b) != (1, 0))
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v)
