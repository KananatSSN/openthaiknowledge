"""ข้อ 9 — the value is (2 sin 80° − sin 40°)/cos 40°, and 2 sin(120° − 40°) = √3 cos 40° + sin 40°, so it is √3 = tan(−120°).

The form is 4 sin t − tan t with t in degrees. ``solve`` uses 2 sin 2t = 4 sin t cos t; ``check`` evaluates as printed."""
import math

PARAMS = {'t': 40}
ANSWER = math.sqrt(3)
VARIANTS = [{'t': 60}, {'t': 20}, {'t': 100}]


def solve(t):
    r = math.radians(t)
    return (2 * math.sin(2 * r) - math.sin(r)) / math.cos(r)


def check(t):
    r = math.radians(t)
    return 4 * math.sin(r) - math.tan(r)
