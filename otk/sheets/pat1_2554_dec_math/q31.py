"""ข้อ 31 — tan 20° + 4 sin 20° = (sin 20° + 2 sin 40°)/cos 20° = √3 and sin 20° sin 40° sin 80° = √3/8, so the value is 8.

4 is ``k``; other values add (k − 4) sin 20° to the top. ``check`` evaluates the printed expression."""
import math

PARAMS = {'k': 4}
ANSWER = 8
VARIANTS = [{'k': 0}, {'k': 3}, {'k': 10}]


def solve(k):
    return 8 + 8 * (k - 4) * math.sin(math.pi / 9) / math.sqrt(3)


def check(k):
    s = lambda d: math.sin(math.radians(d))
    return (math.tan(math.radians(20)) + k * s(20)) / (s(20) * s(40) * s(80))
