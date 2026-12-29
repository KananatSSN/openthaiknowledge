"""ข้อ 30 — iI, −I, −iI and I are closed under multiplication. det(−A) = det A for 2 × 2, and (1 + i)⁻¹ = (1 − i)/2.

``check`` tests matrices."""
from itertools import product

PARAMS = {'z': 1j}                              # A = zI in statement 5
ANSWER = '5'
VARIANTS = [{'z': 2}]


def solve(z=1j):
    return '5' if z ** 4 == 1 else 'ไม่มี'


def check(z=1j):
    M = list(product((-1, 0, 1), repeat=4))

    def mul(p, q):
        return (p[0] * q[0] + p[1] * q[2], p[0] * q[1] + p[1] * q[3], p[2] * q[0] + p[3] * q[2], p[2] * q[1] + p[3] * q[3])

    def det(p):
        return p[0] * p[3] - p[1] * p[2]
    E = (1, 0, 0, 1)
    one = all(det([-x for x in a]) == -det(a) for a in M)
    two = all(det([x + y for x, y in zip(a, b)]) == 0 for a in M for b in M if det(a) == det(b) == 0)
    three = all(a == E or b == E for a in M for b in M if mul(a, b) == mul(b, a))
    B, R = (2, 1, 1, 1), (1, -1, -1, 2)
    four = mul([x * (1 + 1j) for x in B], [x * (1 + 1j) / 2 for x in R]) == E
    S = [tuple(x * z ** k for x in E) for k in range(4)]
    five = all(mul(a, b) in S for a in S for b in S) and all(any(mul(a, b) == E for b in S) for a in S)
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if v) or 'ไม่มี'
