"""ข้อ 33 — u · (v − w) = 0 only says that v − w is at right angles to u. The others: (4, −3)/5; w − u = 4(w + v); (a − b)u = 0; the two vectors in 5 are not parallel.

``check`` tests vectors with small coordinates."""
from fractions import Fraction as F
from itertools import product

PARAMS = {'every': False}                       # 4 holds for every u, not for one
ANSWER = '4'
VARIANTS = [{'every': True}]


def solve(every=False):
    return 'ไม่มี' if every else '4'


def check(every=False):
    V = list(product(range(-2, 3), repeat=2))

    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1]
    s, n = (1 - 5, 4 - 1), (F(4, 5), F(-3, 5))
    one = dot(n, n) == 1 and s[0] * n[1] == s[1] * n[0] and dot(s, n) < 0
    two = True
    for v in V:
        for w in V:
            u = tuple(2 * (F(q, 2) - 2 * p - 2 * q) for p, q in zip(v, w))
            a, b = (w[0] - u[0], w[1] - u[1]), (w[0] + v[0], w[1] + v[1])
            two = two and a[0] * b[1] == a[1] * b[0]
    N = [u for u in V if u != (0, 0)]
    three = all(a == b for u in N for a in range(-3, 4) for b in range(-3, 4) if (a * u[0], a * u[1]) == (b * u[0], b * u[1]))
    if every:
        four = all(v == w for v in V for w in V if all(dot(u, v) == dot(u, w) for u in N))
    else:
        four = all(v == w for u in N for v in V for w in V if dot(u, v) == dot(u, w))
    five = F(1, 2) * F(-1, 2) - 2 * 2 != 0
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if not v) or 'ไม่มี'
