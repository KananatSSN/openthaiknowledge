"""ข้อ 25 — x(x + 1)(x + 2)(x + 3) + 1 = (x² + 3x + 1)², so every x gives one y and different x give different y: 2556.

``check`` takes whole square roots; top is the 2556."""
from math import isqrt

PARAMS = {'top': 2556}
ANSWER = 2556
VARIANTS = [{'top': 100}]


def solve(top=2556):
    return len({x * x + 3 * x + 1 for x in range(1, top + 1)})


def check(top=2556):
    found = set()
    for x in range(1, top + 1):
        n = x * (x + 1) * (x + 2) * (x + 3) + 1
        if isqrt(n) ** 2 == n:
            found.add(isqrt(n))
    return len(found)

