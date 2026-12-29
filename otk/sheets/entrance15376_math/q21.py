"""ข้อ 21 — 19π/6 is 7π/6 and both factors are negative; tan A > 0 with cos A < 0 puts A in the third quadrant, sin A = −5/13.

``check`` evaluates both statements."""
from math import atan2, cos, hypot, pi, sin, sqrt

PARAMS = {'said': 13 / 5, 'tan': (5, 12)}
ANSWER = 'ก, ข'
VARIANTS = [{'said': -13 / 5}, {'tan': (3, 4), 'said': 5 / 4}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(said=13 / 5, tan=(5, 12)):
    return _label((-1) * (-1) > 0, abs(hypot(*tan) / tan[0] - said) < 1e-12)


def check(said=13 / 5, tan=(5, 12)):
    a = atan2(-tan[0], -tan[1])
    return _label(abs(cos(19 * pi / 6) * sin(11 * pi / 6) - sqrt(3) / 4) < 1e-12, abs(1 / sin(pi + a) - said) < 1e-9)
