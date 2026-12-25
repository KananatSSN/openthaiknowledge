"""ข้อ 8 — cos 50° = cos(60° − 10°) makes the top √3 cos 40°, and the bottom is cos 20° − cos 80° = sin 50° = cos 40°:
arctan √3 = 60°.

The form is (k cos t − cos(60° − t))/(sin(60° + t) − cos(90° − t)), answer in degrees. ``check`` evaluates it."""
import math

PARAMS = {'t': 10, 'k': 2}
ANSWER = 60
VARIANTS = [{'t': 25}, {'k': 1}, {'t': 40, 'k': 3}]


def solve(t, k):
    r = math.radians(t)
    top = (k - 0.5) * math.cos(r) - math.sqrt(3) / 2 * math.sin(r)
    return math.degrees(math.atan(top / math.sin(math.pi / 3 - r)))


def check(t, k):
    c, s = (lambda d: math.cos(math.radians(d))), (lambda d: math.sin(math.radians(d)))
    return math.degrees(math.atan((k * c(t) - c(60 - t)) / (s(60 + t) - c(90 - t))))
