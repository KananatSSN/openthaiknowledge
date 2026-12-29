"""ข้อ 41 — (2 sin² x − 1)(sin² x + 2) ≥ 0, so x is in [π/4, 3π/4] or [5π/4, 7π/4].

``check`` tests every degree."""
from math import pi, sin

PARAMS = {'k': 2}
ANSWER = '3'
VARIANTS = [{'k': 5}]
_O = (((30, 180),), ((45, 270),), ((30, 135), (225, 330)), ((45, 135), (180, 270)))


def _pick(s):
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if all(any(a <= d <= b for a, b in o) for d in s))


def solve(k=2):
    return _pick({2: (45, 90, 135, 225, 270, 315), 5: (90, 270)}[k])


def check(k=2):
    s = [sin(d * pi / 180) for d in range(361)]
    return _pick([d for d in range(361) if 2 * s[d] ** 4 + 3 * s[d] ** 2 - k >= -1e-9])
