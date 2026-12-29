"""ข้อ 12 — a = 1/sin² θ, and the product is −cos² 2θ = −(1 − 2/a)².

``check`` adds the series up and compares the options."""
from math import cos, pi, sin

PARAMS = {'swap': False}                        # True: cos 2θ in place of cos(π − 2θ)
ANSWER = '1'
VARIANTS = [{'swap': True}]


def solve(swap=False):
    return '2' if swap else '1'


def check(swap=False):
    left = {1, 2, 3, 4}
    for t in (0.6, 1.0, 1.3, 2.2):
        a = sum(cos(t) ** (2 * k) for k in range(2000))
        v = cos(2 * t if swap else pi - 2 * t) * sin(pi / 2 - 2 * t)
        options = (-((a - 2) / a) ** 2, ((a - 2) / a) ** 2, -(a / (a + 2)) ** 2, (a / (a + 2)) ** 2)
        left &= {i for i, o in enumerate(options, 1) if abs(o - v) < 1e-9}
    return ', '.join(map(str, sorted(left)))
