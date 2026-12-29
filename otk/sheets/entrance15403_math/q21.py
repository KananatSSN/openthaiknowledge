"""ข้อ 21 — It is 1/(cos θ + sin θ) = 1 where cos 2θ ≠ 0, so θ = 2nπ or 2nπ + π/2. At nπ ± π/4 the denominator is 0.

``check`` tests every whole degree of one turn."""
from math import cos, radians, sin

PARAMS = {'cleared': False}                     # the equation after multiplying by cos 2θ
ANSWER = '4'
VARIANTS = [{'cleared': True}]


def solve(cleared=False):
    return '2' if cleared else '4'


def check(cleared=False):
    s = set()
    for d in range(360):
        t = radians(d)
        if abs(cos(t) - sin(t) - cos(2 * t)) < 1e-12 and (cleared or abs(cos(2 * t)) > 1e-12):
            s.add(d)

    def turn(*pairs):
        return {(b + 180 * n * k) % 360 for k, b in pairs for n in range(4)}     # nπ is 180n, 2nπ is 360n
    opts = (turn((1, -45), (2, 0), (2, 90)), turn((1, 45), (2, 0), (2, 90)), turn((1, 45), (2, 135), (2, -135)), turn((2, 0), (2, 90)))
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if o == s) or '5'
