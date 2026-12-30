"""ข้อ 9 — Both inner values are √(1 − x²), and arcsin t + arccos t = π/2.

``check`` evaluates at several x; the variant has arcsin in place of the outer arccos, at x = 0.6."""
from math import acos, asin, cos, pi, sin

PARAMS = {'outer': 'arccos'}
ANSWER = pi / 2
VARIANTS = [{'outer': 'arcsin'}]


def solve(outer='arccos'):
    return pi / 2 if outer == 'arccos' else 2 * asin(0.8)


def check(outer='arccos'):
    xs = (-0.9, -0.3, 0, 0.6, 1) if outer == 'arccos' else (0.6, -0.6)
    values = {round(asin(cos(asin(x))) + (acos if outer == 'arccos' else asin)(sin(acos(x))), 9) for x in xs}
    assert len(values) == 1
    return values.pop()
