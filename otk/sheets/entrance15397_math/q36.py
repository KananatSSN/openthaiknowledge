"""ข้อ 36 — |z| = 1 with multiplication is a group, so 3 is wrong; the positive reals have no 0, so 4 is wrong as well.

``check`` tests closure, identity and inverses on samples. (The key names 3 only.)"""
from math import cos, pi, sin, sqrt

PARAMS = {'positive': True}                     # the positive reals, or all the reals
ANSWER = '3, 4'
VARIANTS = [{'positive': False}]


def solve(positive=True):
    return '3, 4' if positive else '3'


def check(positive=True):
    z = [complex(-1, sqrt(3)), complex(-1, -sqrt(3))]
    if any(abs(w * w + 2 * w + 4) > 1e-9 for w in z):
        return None
    one = all(abs(a.conjugate() / b - 1) < 1e-9 for a, b in (z, z[::-1]))
    two = abs(abs(1) - abs(-1)) == 0
    C = [complex(cos(k * pi / 7), sin(k * pi / 7)) for k in range(14)]
    group = all(abs(abs(a * b) - 1) < 1e-9 for a in C for b in C) and any(abs(e - 1) < 1e-9 for e in C) \
        and all(any(abs(a * b - 1) < 1e-9 for b in C) for a in C)
    R = [k / 2 for k in range(1 if positive else -20, 21)]
    four = any(all(a + e == a for a in R) for e in R) and all(any(a + b == 0 for b in R) for a in R)
    return ', '.join(str(i) for i, v in enumerate((one, two, not group, four), 1) if not v)
