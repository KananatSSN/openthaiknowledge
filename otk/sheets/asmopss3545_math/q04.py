"""ข้อ 4 — cos 60° − cos 80° = 2 sin 70° sin 10°, so the top is sin 20° cos 20° = ½ sin 40° = ½ cos 50°.

``solve`` turns the products into sums; ``check`` puts the numbers in."""
from math import cos, radians

PARAMS = {'b': 60}
ANSWER = 0.5
VARIANTS = [{'b': 40}]


def solve(b=60):
    s = [cos(radians(t)) for t in (10 + b, 10 - b, 90, 70)]
    return (s[0] + s[1] - s[2] - s[3]) / 2 / cos(radians(50))


def check(b=60):
    c, d, e, f = (cos(radians(t)) for t in (10, b, 80, 50))
    return (c * d - c * e) / f
