"""ข้อ 29 — Turning by 60° gives a straight way: 36 + 100 + 60 = 14².

``check`` moves P towards the best point; a and c are AB = 6 and BC = 10."""
from cmath import pi, rect
from math import isqrt

PARAMS = {'a': 6, 'c': 10}
ANSWER = 14
VARIANTS = [{'a': 7, 'c': 8}]


def solve(a=6, c=10):
    return isqrt(a * a + c * c + a * c)


def check(a=6, c=10):
    A, B, C = rect(a, pi / 3), 0j, complex(c, 0)
    P = (A + B + C) / 3
    for _ in range(20000):                       # Weiszfeld's steps
        w = [1 / abs(P - X) for X in (A, B, C)]
        P = (w[0] * A + w[1] * B + w[2] * C) / sum(w)
    return round(abs(P - A) + abs(P - B) + abs(P - C), 6)

