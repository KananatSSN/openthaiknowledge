"""ข้อ 28 — The product is commutative and distributes, but moving the brackets changes it.

``check`` tests small matrices, twice the product to stay with whole numbers."""
from itertools import product

PARAMS = {'diagonal': False}                    # only diagonal matrices
ANSWER = '3'
VARIANTS = [{'diagonal': True}]


def solve(diagonal=False):
    return 'ไม่มี' if diagonal else '3'


def check(diagonal=False):
    M = [m for m in product((0, 1, 2), repeat=4) if not diagonal or m[1] == m[2] == 0][::2]

    def mul(p, q):
        return (p[0] * q[0] + p[1] * q[2], p[0] * q[1] + p[1] * q[3], p[2] * q[0] + p[3] * q[2], p[2] * q[1] + p[3] * q[3])

    def star(p, q):
        return tuple((x + y) / 2 for x, y in zip(mul(p, q), mul(q, p)))

    def add(p, q):
        return tuple(x + y for x, y in zip(p, q))
    t = (all(star(a, a) == mul(a, a) for a in M), all(star(a, b) == star(b, a) for a in M for b in M),
         all(star(star(a, b), c) == star(a, star(b, c)) for a in M for b in M for c in M[::3]),
         all(star(a, add(b, c)) == add(star(a, b), star(a, c)) for a in M for b in M for c in M[::3]))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v) or 'ไม่มี'
