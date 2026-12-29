"""ข้อ 1 — 3 is 1 + 1 − ½ − ½ + 2 = 3 = tan² 60°. 1 is √3/2; the cosine rises after 3π/2 and the sine falls after π/2; in 5 the left side is sec² A.

``check`` works the statements out."""
from math import cos, pi, sin, tan

PARAMS = {'k': 3}                               # k·tan²(π/6) in statement 3
ANSWER = '3'
VARIANTS = [{'k': 6}]


def solve(k=3):
    return '3' if k / 3 + 1 - 0.5 - 0.5 + 2 == 3 else 'ไม่มี'


def check(k=3):
    one = 2 * cos(5 * pi / 3) * sin(7 * pi / 3) < 0

    def rises(f, a, b, s=1):
        v = [s * f(a + (b - a) * j / 40) for j in range(41)]
        return all(x < y for x, y in zip(v, v[1:]))
    v = k * tan(pi / 6) ** 2 + 4 / 3 * cos(pi / 6) ** 2 - 1 / tan(pi / 4) ** 2 / 2 - 2 / 3 * sin(pi / 3) ** 2 + 1 / cos(pi / 3) ** 4 / 8
    five = all(abs(1 / cos(a) / sin(pi / 2 - a) - tan(a) - tan(pi / 2 - a)) < 1e-9 for a in (0.3, 0.9))
    t = (one, rises(cos, 3 * pi / 2, 2 * pi, -1), abs(v - tan(pi / 3) ** 2) < 1e-9, rises(sin, pi / 2, 3 * pi / 2), five)
    return ', '.join(str(i) for i, x in enumerate(t, 1) if x) or 'ไม่มี'
