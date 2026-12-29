"""ข้อ 13 — (x² + y²)² = 2c²(x² − y²) becomes r⁴ = 2c²r² cos 2θ.

``check`` takes points from the options and tests the equation."""
from math import cos, sin, tan

PARAMS = {'right': 'squares'}                   # 2c²x² − 2c²y², or 4c²xy
ANSWER = '4'
VARIANTS = [{'right': 'product'}]


def solve(right='squares'):
    return '4' if right == 'squares' else '3'


def check(right='squares'):
    opts = (lambda t: tan(2 * t), lambda t: 1 / tan(2 * t), lambda t: sin(2 * t), lambda t: cos(2 * t))
    c, ok = 1.5, []
    for i, o in enumerate(opts, 1):
        good = True
        for t in (0.1, 0.3, 0.6):
            r = (2 * c * c * o(t)) ** 0.5
            x, y = r * cos(t), r * sin(t)
            lead = 2 * c * c * (x * x - y * y) if right == 'squares' else 4 * c * c * x * y
            good = good and abs(x ** 4 + y ** 4 - lead + 2 * x * x * y * y) < 1e-9
        if good:
            ok.append(str(i))
    return ', '.join(ok)
