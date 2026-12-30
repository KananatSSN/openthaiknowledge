"""ข้อ 86 — Both parts must be at their greatest: x + y = 1 and x − y = −1, so x = 0, y = 1 and the value is π.

``check`` searches a grid of x and y; k is the multiple of π on the right side, 3/2 or the least value −1/2."""
from math import acos, asin, pi

PARAMS = {'k': 3 / 2}
ANSWER = pi
VARIANTS = [{'k': -1 / 2}]


def solve(k=3 / 2):
    # least value: x + y = −1 and x − y = 1, so x = 0 and y = −1
    return pi if k > 0 else 0


def check(k=3 / 2):
    found = set()
    for i in range(-40, 41):
        for j in range(-40, 41):
            x, y = i / 20, j / 20
            if abs(x + y) <= 1 and abs(x - y) <= 1 and abs(asin(x + y) + acos(x - y) - k * pi) < 1e-9:
                found.add((x, y))
    assert len(found) == 1
    x, y = found.pop()
    return asin(y) + acos(x)
