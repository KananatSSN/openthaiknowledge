"""ข้อ 26 — Only 1 is right: the determinant in 2 has c⁴, A may be nilpotent in 3, and A = I breaks 4.

``check`` tests small matrices."""
from itertools import product

PARAMS = {'n': 2}                               # cⁿ in statement 2
ANSWER = '2'
VARIANTS = [{'n': 4}]


def solve(n=2):
    return '3' if n == 4 else '2'


def check(n=2):
    def mul(p, q):
        return (p[0] * q[0] + p[1] * q[2], p[0] * q[1] + p[1] * q[3], p[2] * q[0] + p[3] * q[2], p[2] * q[1] + p[3] * q[3])

    def det(p):
        return p[0] * p[3] - p[1] * p[2]
    M = list(product((-1, 0, 1), repeat=4))
    e, z = (1, 0, 0, 1), (0, 0, 0, 0)
    one = all(d == -1 and b * c == 0 for b, c, d in product(range(-4, 5), repeat=3) if (1, b, c, d) != e and mul((1, b, c, d), (1, b, c, d)) == e)
    two = all(det(mul([c * x for x in a], [c * x for x in b])) == c ** n * det(a) * det(b) for a in M for b in M[::5] for c in (2, 3))
    three = all(a == z or s == z for a in M for s in M if mul(mul(a, a), s) == z)       # s = B + C
    four = all(det(a) == -1 for a in M if (a[0], a[2], a[1], a[3]) == mul(a, a))
    return {4: '1', 3: '2', 2: '3', 1: '4'}[sum(not v for v in (one, two, three, four))]
