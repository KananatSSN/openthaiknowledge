"""ข้อ 10 — |z| = |z − 2| puts z on Re z = 1 and |z|² = 4, so z = 1 ± √3 i.

``check`` searches for the points on two circles; k is the number over |z|."""
from math import atan2, cos, pi, sin, sqrt

PARAMS = {'k': 4}
ANSWER = '1 ± √3 i'
VARIANTS = [{'k': 6}]


def solve(k=4):
    return f'1 ± √{k - 1} i'


def check(k=4):
    r, lo, hi = sqrt(k), 0.0, pi
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if abs(complex(r * cos(t), r * sin(t)) - 2) < r else (lo, t)
    z = complex(r * cos(lo), r * sin(lo))
    assert abs(z.real - 1) < 1e-9 and abs(abs(z.conjugate() - 2) - r) < 1e-9 and atan2(z.imag, z.real) > 0
    return f'{round(z.real)} ± √{round(z.imag ** 2)} i'
