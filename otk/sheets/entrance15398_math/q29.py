"""ข้อ 29 — In 4, A² − 3A + 2I = 0, so A⁻¹ = (3I − A)/2.

``check`` multiplies A by each proposed inverse."""
from math import cos, sin, sqrt

PARAMS = {'f': 1}                               # statement 4: A⁻¹ = f(3I − A)
ANSWER = '4'
VARIANTS = [{'f': 0.5}]


def solve(f=1):
    return 'ไม่มี' if f == 0.5 else '4'


def check(f=1):
    def mul(p, q):
        return (p[0] * q[0] + p[1] * q[2], p[0] * q[1] + p[1] * q[3], p[2] * q[0] + p[3] * q[2], p[2] * q[1] + p[3] * q[3])

    def one(p, q):
        return all(abs(x - y) < 1e-9 for x, y in zip(mul(p, q), (1, 0, 0, 1)))
    a = (cos(0.7), sin(0.7), -sin(0.7), cos(0.7))
    b = (-0.5, sqrt(3) / 2, -sqrt(3) / 2, -0.5)
    c, d = (1, 2, 2, 3), (1, -1, 0, 2)
    t = (one(a, (a[0], a[2], a[1], a[3])), one(b, mul(b, b)), one(c, (c[0] - 4, c[1], c[2], c[3] - 4)),
         one(d, [f * v for v in (3 - d[0], -d[1], -d[2], 3 - d[3])]))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v) or 'ไม่มี'
