"""ข้อ 22 — z₂ = cis 196°, so the power is cis(−184° · 15) = cis 120°.

``check`` multiplies the quotient out."""
from math import cos, pi, sin

PARAMS = {'n': 15}
ANSWER = '-0.5, 0.866025'                       # real and imaginary part
VARIANTS = [{'n': 45}, {'n': 30}]


def _say(re, im):
    return f'{round(re, 6) + 0:g}, {round(im, 6) + 0:g}'


def solve(n=15):
    t = (12 - 196) * n % 360 * pi / 180
    return _say(cos(t), sin(t))


def check(n=15):
    d = pi / 180
    w = complex(cos(12 * d), sin(12 * d)) / complex(-cos(16 * d), -sin(16 * d))
    p = 1
    for _ in range(n):
        p *= w
    return _say(p.real, p.imag)
