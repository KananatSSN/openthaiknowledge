"""ข้อ 20 — 2 sin A (cos 36° − cos 72°) = 2 sin A · ½.

``check`` tests several angles."""
from math import cos, pi, sin

PARAMS = {'k': 2}                               # the second angle kπ/5
ANSWER = '5'
VARIANTS = [{'k': 1}]


def solve(k=2):
    return '5' if k == 2 else '3'


def check(k=2):
    ok = {'1', '2', '3', '4', '5'}
    for a in (0.3, 1, 2.5):
        v = sin(pi / 5 + a) - sin(pi / 5 - a) + sin(k * pi / 5 - a) - sin(k * pi / 5 + a)
        for i, o in enumerate((sin(pi / 5), cos(pi / 5), 0, cos(a), sin(a)), 1):
            if abs(o - v) > 1e-9:
                ok.discard(str(i))
    return ', '.join(sorted(ok))
