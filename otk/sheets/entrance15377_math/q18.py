"""ข้อ 18 — ก the four sines are sin θ, cos θ, −sin θ, −cos θ; ข tan x < 1 < cot x below π/4.

``check`` evaluates both at many angles."""
from math import pi, sin, tan

PARAMS = {'top': 0.25}
ANSWER = 'ก, ข'
VARIANTS = [{'top': 0.5}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(top=0.25):
    return _label(True, top <= 0.25)


def check(top=0.25):
    first = all(abs(sum(sin(k * pi / 2 + t / 7) for k in range(4))) < 1e-12 for t in range(-50, 50))
    xs = [pi * top * i / 500 for i in range(1, 500)]
    return _label(first, all(tan(x) < 1 / tan(x) for x in xs))
