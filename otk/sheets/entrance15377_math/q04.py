"""ข้อ 4 — det A = 1 − x² = u, so 4u² + u³/u = 45 and u = ±3; only u = −3 gives real x, ±2.

``check`` evaluates the determinants for x in quarters."""
from fractions import Fraction as F

PARAMS = {'total': 45}
ANSWER = 6
VARIANTS = [{'total': 320}, {'total': 1125}]


def solve(total=45):
    x = (1 + (total / 5) ** 0.5) ** 0.5
    return 2 * x + x


def check(total=45):
    out = []
    for i in range(-40, 41):
        x = F(i, 4)
        a, b, c, d = x, -1, 1, -x
        det = a * d - b * c
        if det:
            s = [a * a + b * c, a * b + b * d, c * a + d * c, c * b + d * d]
            if 4 * (s[0] * s[3] - s[1] * s[2]) + (1 - x * x) ** 3 / det == total:
                out.append(x)
    b, a = out
    return 2 * a - b
