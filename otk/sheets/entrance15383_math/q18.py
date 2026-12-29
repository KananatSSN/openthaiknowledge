"""ข้อ 18 — a² = 1 − 2 sin θ cos θ.

``check`` compares the options at several angles."""
from math import cos, sin

PARAMS = {'sign': -1}                           # sin θ + sign · cos θ = a
ANSWER = '1'
VARIANTS = [{'sign': 1}]


def solve(sign=-1):
    return '1' if sign == -1 else 'ไม่มี'       # with a plus it is (a² − 1)/2


def check(sign=-1):
    options = (lambda a: (1 - a * a) / 2, lambda a: (1 + a * a) / 2, lambda a: (1 - a) / 2, lambda a: (1 + a) / 2)
    ts = (0.3, 1.1, 2.0, 4.4)
    return ', '.join(str(i) for i, o in enumerate(options, 1)
                     if all(abs(o(sin(t) + sign * cos(t)) - sin(t) * cos(t)) < 1e-9 for t in ts)) or 'ไม่มี'
