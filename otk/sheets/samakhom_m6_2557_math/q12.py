"""ข้อ 12 — (1) fails for x = 0.6, y = −0.8, so it is false; in (2) 1 − x(1 − x) is always positive, so it is true.

``first`` says whether x and y must be positive; ``c`` is the 1 of arctan(1 − x), with c/(1 − cx + x²) on the right. The answer is
((1), (2)). ``check`` samples x."""
import math

PARAMS = {'first': 'all', 'c': 1}
ANSWER = (False, True)
VARIANTS = [{'first': 'positive'}, {'c': 3}, {'first': 'positive', 'c': 5}]


def solve(first, c):
    return first == 'positive', c * c < 4


def check(first, c):
    one = True
    for d in range(1, 360):
        x, y = math.cos(math.radians(d)), math.sin(math.radians(d))
        if d % 90 and (first == 'all' or x > 0 and y > 0):
            one &= abs(math.atan((1 - x) / y) + math.atan((1 - y) / x) - math.pi / 4) < 1e-9
    two = True
    for k in range(-500, 501):
        x = k / 37
        two &= abs(math.atan(x) + math.atan(c - x) - math.atan(c / (1 - c * x + x * x))) < 1e-9
    return one, two
