"""ข้อ 25 — ก 4^(−log₂x) = x⁻²; ข log base 1/2 of 1/x is log₂ x, which rises.

``check`` evaluates both for many x."""
from math import log

PARAMS = {'power': 2, 'base': 0.5}
ANSWER = 'ก, ข'
VARIANTS = [{'power': 4}, {'base': 2}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(power=2, base=0.5):
    return _label(power == 2, base < 1)


def check(power=2, base=0.5):
    xs = [k / 8 for k in range(1, 200)]
    h = [log(1 / x) / log(base) for x in xs]
    return _label(all(abs(4 ** (-log(x) / log(2)) * x ** power - 1) < 1e-9 for x in xs), all(p < q for p, q in zip(h, h[1:])))
