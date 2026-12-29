"""ข้อ 17 — cos x = √3/2 and sin(x + y) = 1 give x = 30°, y = 60°; tan 120°.

``check`` multiplies the matrices for every pair of whole degrees."""
from math import cos, pi, sin, tan

PARAMS = {'x': 30}                              # the right side is the product at x with x + y = 90°
ANSWER = -1.7320508075688772
VARIANTS = [{'x': 60}, {'x': 45}]


def solve(x=30):
    return tan((90 + x) * pi / 180)


def check(x=30):
    s, c = [sin(d * pi / 180) for d in range(361)], [cos(d * pi / 180) for d in range(361)]
    goal = (2 * s[x] * c[x], s[x], c[x], 1)
    found = [(p, q) for p in range(181) for q in range(181)
             if max(abs(a - b) for a, b in zip((s[p] * c[p] + c[p] * s[p], s[p] * s[p + q], c[p], s[p + q]), goal)) < 1e-9]
    (p, q), = found
    return tan((2 * p + q) * pi / 180)
