"""ข้อ 70 — f → −(√x + 1)(x + 1) = −4, while g → 1 from the left and −1 from the right: option 3.

``check`` evaluates close to 1 on both sides; v is the value given to f at 1."""
from math import sqrt

PARAMS = {'v': -4}
ANSWER = '3'
VARIANTS = [{'v': 4}]


def solve(v=-4):
    return '3' if v == -4 else 'ไม่มี'


def check(v=-4):
    def f(x):
        return (x * x - 1) / (1 - sqrt(x))

    def g(x):
        return abs(1 - x) / (1 - abs(x))
    h = 1e-6
    fl, fr, gl, gr = f(1 - h), f(1 + h), g(1 - h), g(1 + h)
    f_has, g_has = abs(fl - fr) < 1e-4, abs(gl - gr) < 1e-4
    good = (not f_has, g_has, f_has and abs((fl + fr) / 2 - v) < 1e-4, g_has and abs(gl - 1) < 1e-4)
    return ', '.join(k for k, ok in zip('1234', good) if ok) or 'ไม่มี'
