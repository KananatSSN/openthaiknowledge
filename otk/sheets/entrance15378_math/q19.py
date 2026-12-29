"""ข้อ 19 — sec θ − cos θ = sin²θ/cos θ, so cos θ must stay negative.

``check`` evaluates it at many angles of each interval."""
from fractions import Fraction as F
from math import cos, pi

PARAMS = {'sign': -1}
ANSWER = '2'
VARIANTS = [{'sign': 1}]
_I = ((0, F(2, 3)), (F(1, 2), F(5, 4)), (1, F(5, 3)), (F(3, 2), 2))


def solve(sign=-1):
    return ', '.join(str(i) for i, (a, b) in enumerate(_I, 1)
                     if (a >= F(1, 2) and b <= F(3, 2) if sign < 0 else b <= F(1, 2) or a >= F(3, 2)))


def check(sign=-1):
    out = []
    for i, (a, b) in enumerate(_I, 1):
        ts = [pi * (float(a) + float(b - a) * k / 1009) for k in range(1, 1009)]
        if all(sign * (1 / cos(t) - cos(t)) >= 0 for t in ts):
            out.append(str(i))
    return ', '.join(out)
