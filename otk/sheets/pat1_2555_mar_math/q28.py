"""ข้อ 28 — tan 5° + tan 85° = 2/sin 10°, so it is 3/sin 10° − 12 cos 20° = (3 − 12 sin 10° + 24 sin³ 10°)/sin 10° = 6, using
3 sin 10° − 4 sin³ 10° = ½.

The 12 is ``k``; other values add (12 − k) sin 70°. ``check`` evaluates the printed expression."""
import math

PARAMS = {'k': 12}
ANSWER = 6
VARIANTS = [{'k': 0}, {'k': 10}, {'k': 20}]


def solve(k):
    return 6 + (12 - k) * math.cos(math.radians(20))


def check(k):
    r = math.radians
    return 2 * math.sin(r(60)) ** 2 * (math.tan(r(5)) + math.tan(r(85))) - k * math.sin(r(70))
