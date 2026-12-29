"""ข้อ 20 — the foot of the height splits BC into √2 · √3 and √2, so the area is √2 · √2(√3 + 1)/2.

``check`` finds the sides by the sine rule."""
from math import pi, sin, sqrt, tan

PARAMS = {'h2': 2, 'B': 30, 'C': 45}
ANSWER = 2.732050807568877
VARIANTS = [{'C': 60}, {'h2': 6}]


def solve(h2=2, B=30, C=45):
    d = pi / 180
    return h2 * (1 / tan(B * d) + 1 / tan(C * d)) / 2


def check(h2=2, B=30, C=45):
    d = pi / 180
    ab = sqrt(h2) / sin(B * d)
    bc = ab * sin((180 - B - C) * d) / sin(C * d)
    return ab * bc * sin(B * d) / 2
