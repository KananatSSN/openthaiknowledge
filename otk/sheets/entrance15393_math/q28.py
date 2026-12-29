"""ข้อ 28 — A² = I, so B = 4I and the product is 4I.

``check`` multiplies the matrices for one angle."""
from math import cos, sin

PARAMS = {'k': 2}                               # B = A² + (A⁻¹)² + kI
ANSWER = '2'
VARIANTS = [{'k': 0}]


def solve(k=2):
    return {2: '1', 4: '2'}[2 + k]


def check(k=2):
    def mul(p, q):
        return (p[0] * q[0] + p[1] * q[2], p[0] * q[1] + p[1] * q[3], p[2] * q[0] + p[3] * q[2], p[2] * q[1] + p[3] * q[3])
    a = (cos(0.7), sin(0.7), sin(0.7), -cos(0.7))
    d = a[0] * a[3] - a[1] * a[2]
    inv2 = mul(*[(a[3] / d, -a[1] / d, -a[2] / d, a[0] / d)] * 2)
    b = [p + q + k * i for p, q, i in zip(mul(a, a), inv2, (1, 0, 0, 1))]
    r = mul(inv2, b)
    opts = ((2, 0, 0, 2), (4, 0, 0, 4), [4 * x for x in a], [8 * x for x in a])
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if all(abs(x - y) < 1e-9 for x, y in zip(o, r)))
