"""ข้อ 12 — (1) sin⁻¹ takes every cos x, and cos(π/2 − h) = sin h = cos x; (2) h(x) = h(−x).

``check`` samples h."""
from math import asin, cos, pi

PARAMS = {'whole': True}                        # False: h only on [0, π]
ANSWER = '(1)'
VARIANTS = [{'whole': False}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(whole=True):
    # on [0, π] the domain is no longer all real numbers, but h is one-to-one
    return _label(whole, not whole)


def check(whole=True):
    xs = [k * pi / 40 for k in (range(-200, 201) if whole else range(41))]
    h = [asin(max(-1, min(1, cos(x)))) for x in xs]
    first = all(abs(cos(pi / 2 - v) - cos(x)) < 1e-9 for x, v in zip(xs, h)) and min(xs) < 0
    return _label(first, len({round(v, 6) for v in h}) == len(h))
