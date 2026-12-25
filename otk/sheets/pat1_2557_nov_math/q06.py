"""ข้อ 6 — sin 25° sin(60° + 25°) sin(60° − 25°) = ¼ sin 75°, so the value is ¼ = ½ sin 30° = sin 15° sin 75°.

The form is sin t sin(60° + t) sin(60° − t)/sin d, in degrees. ``check`` evaluates it."""
import math

PARAMS = {'t': 25, 'd': 75}
ANSWER = 0.25
VARIANTS = [{'d': 30}, {'t': 10}, {'t': 40, 'd': 90}]


def solve(t, d):
    return math.sin(math.radians(3 * t)) / (4 * math.sin(math.radians(d)))


def check(t, d):
    s = lambda x: math.sin(math.radians(x))
    return s(t) * s(60 + t) * s(60 - t) / s(d)
