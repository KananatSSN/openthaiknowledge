"""ข้อ 25 — x(x + 1)(x + 2)(x + 3) + 1 = (x² + 3x + 1)², so every x gives one y: 2013.

``check`` takes whole square roots; top is the 2013."""
from math import isqrt

PARAMS = {'top': 2013}
ANSWER = 2013
VARIANTS = [{'top': 100}]


def solve(top=2013):
    return top


def check(top=2013):
    found = set()
    for x in range(1, top + 1):
        v = x * (x + 1) * (x + 2) * (x + 3) + 1
        if isqrt(v) ** 2 == v:
            found.add(isqrt(v))
    return len(found)

