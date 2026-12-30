"""ข้อ 84 — tan 45° = 1 makes the expression in (1) exactly 1; tan(2 arctan(1/3)) = (2/3)/(8/9) = 3/4: only statement 2.

``check`` evaluates both; a is the angle 61°."""
from math import atan, radians, tan

PARAMS = {'a': 61}
ANSWER = '2'
VARIANTS = [{'a': 60}]


def solve(a=61):
    # below 61° the difference of the angles is under 45°
    return '2' if a >= 61 else '1, 2'


def check(a=61):
    p, q = tan(radians(a)), tan(radians(16))
    one = p - q * p - q < 1 - 1e-9
    return ', '.join(k for k, ok in (('1', one), ('2', abs(2 * atan(1 / 3) - atan(3 / 4)) < 1e-12)) if ok)
