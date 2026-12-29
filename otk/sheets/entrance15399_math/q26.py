"""ข้อ 26 — B⁻¹A⁻¹ undoes AB whenever both inverses exist. The others need det B ≠ 0, n = 1 or ad ≠ bc.

``check`` tests 2 × 2 matrices."""
from itertools import product

PARAMS = {'regular': True}                      # statement 4 is about non-singular matrices
ANSWER = '4'
VARIANTS = [{'regular': False}]


def solve(regular=True):
    return '4' if regular else 'ไม่มี'


def check(regular=True):
    M = list(product((-1, 0, 2), repeat=4))

    def mul(p, q):
        return (p[0] * q[0] + p[1] * q[2], p[0] * q[1] + p[1] * q[3], p[2] * q[0] + p[3] * q[2], p[2] * q[1] + p[3] * q[3])

    def det(p):
        return p[0] * p[3] - p[1] * p[2]

    def inv(p):
        d = det(p)
        return p[3] / d, -p[1] / d, -p[2] / d, p[0] / d
    one = all(a == c for b in M[::4] for a in M for c in M[::5] if mul(a, b) == mul(c, b))
    two = all(det([k * x for x in a]) == k * det(a) for a in M for k in (2, 3))
    three = all(det(a) != 0 for a in M)         # another solution exists when the determinant is 0
    four = all(det(a) and det(b) and all(abs(x - y) < 1e-9 for x, y in zip(inv(mul(a, b)), mul(inv(b), inv(a))))
               for a in M for b in M if not regular or (det(a) and det(b)))
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v) or 'ไม่มี'
