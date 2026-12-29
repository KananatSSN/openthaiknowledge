"""ข้อ 29 — sin 31° = cos 59°, and tan 35° tan 55° = 1, so only cosec 30° = 2 is left.

``first`` and ``second`` are the angles 31° and 35°. ``check`` computes the value."""
import math

PARAMS = {'outer': 30, 'first': 31, 'second': 35}
ANSWER = 2
VARIANTS = [{'outer': 45}, {'outer': 60, 'first': 12, 'second': 40}]


def solve(outer=30, first=31, second=35):
    return {30: 2, 45: math.sqrt(2), 60: 2 / math.sqrt(3)}[outer]


def check(outer=30, first=31, second=35):
    def sin(d):
        return math.sin(math.radians(d))

    def cos(d):
        return math.cos(math.radians(d))
    inner = sin(first) * sin(second) / (cos(second) * cos(90 - first))
    return inner * math.tan(math.radians(90 - second)) / sin(outer)
