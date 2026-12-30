"""ข้อ 4 — y ≥ x² + 1 gives y ≥ 1; |y − 1| ≤ 3 gives −2 ≤ y ≤ 4: the common part is 1 ≤ y ≤ 4.

``check`` tests each y on a grid with its own x; k is the right side of the second relation."""
from math import log

PARAMS = {'k': 3}
ANSWER = '{y | 1 ≤ y ≤ 4}'
VARIANTS = [{'k': 2}]


def solve(k=3):
    return f'{{y | 1 ≤ y ≤ {1 + k}}}'


def check(k=3):
    xs = [i / 4 for i in range(-40, 41)]

    def first(y):
        return any(y > x * x and log(y - x * x) >= 0 for x in xs)

    def second(y):
        return any(abs(y - 1) + abs(x) == k for x in xs)
    ys = [y for y in (i / 4 for i in range(-40, 41)) if first(y) and second(y)]
    assert len(ys) == (ys[-1] - ys[0]) * 4 + 1
    return f'{{y | {ys[0]:g} ≤ y ≤ {ys[-1]:g}}}'
