"""ข้อ 14 — sin 2θ = cos θ: cos θ = 0 or sin θ = 1/2.

``check`` tests every whole degree."""
from math import cos, radians, sin

PARAMS = {'right': 'cos'}                       # the right-hand side
ANSWER = '3'
VARIANTS = [{'right': 'sin'}]


def solve(right='cos'):
    return '3' if right == 'cos' else 'ไม่มี'    # sin 2θ = sin θ gives 0°, 60°, 180°, 300°, 360°


def check(right='cos'):
    f = cos if right == 'cos' else sin
    s = set()
    for d in range(361):
        t = radians(d)
        if abs(sin(5 * t) * cos(3 * t) - cos(5 * t) * sin(3 * t) - f(t)) < 1e-9:
            s.add(d)
    opts = ({60, 120, 180, 240}, {30, 90, 150, 210}, {30, 90, 150, 270}, {60, 150, 240, 330})
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if o == s) or 'ไม่มี'
