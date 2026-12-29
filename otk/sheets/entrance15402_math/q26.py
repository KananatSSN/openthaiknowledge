"""ข้อ 26 — For b > 1, b^(1/5) > b^(1/6), and for 0 < b < 1 it is less: 1, 2 and 3 are the wrong way round.
In 4 the arctangent is −75°, which has no real sixth root.

``check`` works out the powers."""
from math import atan, cos, radians, sin, sqrt

PARAMS = {'s': 1}                               # 1 + s·|sin 45°| in statement 3
ANSWER = '5'
VARIANTS = [{'s': -1}]


def solve(s=1):
    return '5' if s == 1 else '3'


def check(s=1):
    b = (abs(cos(radians(1))), abs(1 / sin(radians(2))), 1 + s * abs(sin(radians(45))), atan((1 + sqrt(3)) / (1 - sqrt(3))))
    greater = (True, False, False, True)        # the printed sign is > in 1 and 4
    ok = []
    for i, (v, g) in enumerate(zip(b, greater), 1):
        if v > 0 and (v ** (1 / 5) > v ** (1 / 6)) == g:
            ok.append(str(i))
    return ', '.join(ok) or '5'
