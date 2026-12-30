"""ข้อ 19 — B + C = 36 and D + E + F + G = 36.

``check`` takes actual triangles; a is the area 36."""
from math import cos, sin

PARAMS = {'a': 36}
ANSWER = 108
VARIANTS = [{'a': 50}]


def solve(a=36):
    return 3 * a


def check(a=36):
    out = set()
    for t in (0.3, 0.6, 1.1):
        b, c = a * cos(t) ** 2, a * sin(t) ** 2
        d, e = b * cos(t / 2) ** 2, b * sin(t / 2) ** 2
        f, g = c * cos(t / 3) ** 2, c * sin(t / 3) ** 2
        out.add(round(a + b + c + d + e + f + g, 9))
    return out.pop() if len(out) == 1 else None

