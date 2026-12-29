"""ข้อ 33 — Two parallel vectors cannot make every (a, b). The rest are rules for vectors.

``check`` tests vectors with small whole coordinates."""
from fractions import Fraction as F
from itertools import product

PARAMS = {'free': False}                        # the two vectors in 2 are not parallel
ANSWER = '2'
VARIANTS = [{'free': True}]


def solve(free=False):
    return 'ไม่มี' if free else '2'


def check(free=False):
    V = list(product((-2, 0, 1, 3), repeat=2))

    def dot(p, q):
        return p[0] * q[0] + p[1] * q[1]
    H = V[:6]
    ring = list(zip(H, H[1:] + H[:1]))
    one = sum(q[0] - p[0] for p, q in ring) == 0 == sum(q[1] - p[1] for p, q in ring)
    two = all((b - a + 2 * a - b, 2 * (b - a) + 2 * a - b) == (a, b) for a, b in V)
    two = two and all(p[0] * q[1] != p[1] * q[0] for p in V for q in V if not free or p[0] * q[1] != p[1] * q[0])
    three = all((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2 == dot(p, p) + dot(q, q) - 2 * dot(p, q) for p in V for q in V)
    four = all(p[i] + F(q[i] - p[i], 2) == F(p[i] + q[i], 2) for p in V for q in V for i in (0, 1))
    five = all(dot(p, q) ** 2 <= dot(p, p) * dot(q, q) for p in V for q in V)
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if not v) or 'ไม่มี'
