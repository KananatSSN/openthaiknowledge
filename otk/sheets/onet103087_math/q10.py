"""ข้อ 10 — ∠ฉขค = (180 − 100)/2 = 40° and ∠ฉคข = 45°, so 95°.

``check`` measures with coordinates; a is the 100."""
from cmath import phase
from math import degrees, radians, tan

PARAMS = {'a': 100}
ANSWER = 95
TOL = 1e-09
VARIANTS = [{'a': 110}]


def solve(a=100):
    return 180 - 45 - (180 - a) / 2


def check(a=100):
    t = tan(radians((180 - a) / 2))
    x = 1 / (1 + t)                                            # the lines y = tx and y = 1 - x
    f = complex(x, t * x)
    return round(degrees(abs(phase((1 - f) / (0 - f)))), 9)

