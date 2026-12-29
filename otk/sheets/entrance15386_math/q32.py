"""ข้อ 32 — (1) −1/3 solves the first equation but √x needs x ≥ 0; (2) 1 is only in the second set.

``check`` tests sixths."""
from fractions import Fraction as F

PARAMS = {'k': 2}
ANSWER = 'ไม่มี'
VARIANTS = [{'k': F(1, 2)}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(k=2):
    # (x − 1)/x = k² has x = 1/(1 − k²), which is negative for k > 1
    return _label(k < 1, False)


def check(k=2):
    xs = [F(n, 6) for n in range(-120, 121)]
    a = {x for x in xs if x and (x - 1) / x == F(k) ** 2}
    b = {x for x in xs if x > 0 and x >= 1 and (x - 1) / x == F(k) ** 2}
    c = {x for x in xs if x != 1 and abs(x / (x - 1)) >= k}
    d = {x for x in xs if abs(x) >= k * abs(x - 1)}
    return _label(a == b, c == d)
