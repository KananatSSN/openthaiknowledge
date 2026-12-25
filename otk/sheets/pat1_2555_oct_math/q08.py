"""ข้อ 8 — cos 36° + cos 108° = ½, so (ก) gives −½: wrong. tan(7π/16) − tan(3π/8) = sin(π/16)/(cos(7π/16) cos(3π/8)) = 1/cos(3π/8) =
cosec(π/8): true.

``value`` is the ½ of (ก) and ``deg`` the angle π/8 of (ข). The answer is (ก, ข). ``check`` evaluates both."""
import math

PARAMS = {'value': 0.5, 'deg': 22.5}
ANSWER = (False, True)
VARIANTS = [{'value': -0.5}, {'deg': 45}, {'value': -0.5, 'deg': 157.5}]


def solve(value, deg):
    return value == -0.5, deg % 360 in (22.5, 157.5)


def check(value, deg):
    p = math.pi
    first = math.cos(p / 5) + math.cos(3 * p / 5) + math.cos(p)
    second = math.tan(7 * p / 16) - math.tan(3 * p / 8)
    return abs(first - value) < 1e-9, abs(second * math.sin(math.radians(deg)) - 1) < 1e-9
