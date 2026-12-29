"""ข้อ 18 — A(0, 3/2); AB has slope −2 and meets x = −3 at y = 7.5.

``check`` uses the right angle at A: OA² = OC · (the other part), and similar triangles."""
from fractions import Fraction as F

PARAMS = {'m': F(1, 2)}
ANSWER = 7.5
VARIANTS = [{'m': F(1, 3)}]


def solve(m=F(1, 2)):
    return 3 * m + 3 / m


def check(m=F(1, 2)):
    a = (0, 3 * m)
    for k in range(1, 4000):                    # B(−3, k/60): BC² = AB² + AC²
        b = F(k, 60)
        if b ** 2 == (9 + (b - a[1]) ** 2) + (9 + a[1] ** 2):
            return b
