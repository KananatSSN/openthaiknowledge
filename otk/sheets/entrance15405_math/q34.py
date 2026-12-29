"""ข้อ 34 — z³ + 1 = (z + 1)(z² − z + 1): −1 and ½ ± (√3/2)i.

``check`` cubes the options."""
from math import cos, pi, sin, sqrt

PARAMS = {'c': -1}
ANSWER = '1'
VARIANTS = [{'c': 1}]
_h = sqrt(3) / 2
_O = ((-1, 0.5 + _h * 1j, 0.5 - _h * 1j), (-1, -0.5 + _h * 1j, -0.5 - _h * 1j), (1, 0.5 + _h * 1j, 0.5 - _h * 1j), (1, -1 / sqrt(2) + _h * 1j, -0.5 - _h * 1j))


def solve(c=-1):
    t = pi if c == -1 else 0
    R = [complex(cos((t + 2 * k * pi) / 3), sin((t + 2 * k * pi) / 3)) for k in range(3)]
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if all(min(abs(z - w) for w in o) < 1e-9 for z in R)) or '5'


def check(c=-1):
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if all(abs(z ** 3 - c) < 1e-9 for z in o)) or '5'
