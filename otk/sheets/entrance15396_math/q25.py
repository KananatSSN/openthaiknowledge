"""ข้อ 25 — For a 2 × 2 matrix det(kAᵗ) = k² det A.

``check`` tests the statements on numbers."""
from itertools import product

PARAMS = {'ks': (-2, -1, 1, 2, 3)}              # the values of k in statement 3
ANSWER = '3'
VARIANTS = [{'ks': (1,)}]


def solve(ks=(-2, -1, 1, 2, 3)):
    return '3' if any(k * k != k for k in ks) else 'ไม่มี'


def check(ks=(-2, -1, 1, 2, 3)):
    def mul(p, q):
        return (p[0] * q[0] + p[1] * q[2], p[0] * q[1] + p[1] * q[3], p[2] * q[0] + p[3] * q[2], p[2] * q[1] + p[3] * q[3])

    def det(p):
        return p[0] * p[3] - p[1] * p[2]

    def inv(p):
        d = det(p)
        return p[3] / d, -p[1] / d, -p[2] / d, p[0] / d
    M = list(product((-1, 0, 1, 2), repeat=4))
    one = all(mul((1, 0, 1, 1), (a, 0, b, a)) == mul((a, 0, b, a), (1, 0, 1, 1)) for a in range(-5, 6) for b in range(-5, 6))
    two = all(k not in (1, 4) for k in range(-50, 51) if det((k - 2, 2, 1, k - 3)) != 0)
    three = all(det((k * a[0], k * a[2], k * a[1], k * a[3])) == k * det(a) for a in M for k in ks)
    R = [a for a in M[::9] if det(a)]
    four = all(abs(det(inv(mul(a, b))) - det(inv(b)) * det(inv(a))) < 1e-9 for a in R for b in R)
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if not v) or 'ไม่มี'
