"""ข้อ 4 — B holds the multiples of 6 up to 100, 16 of them, so P(B) has 2¹⁶ members.

``top`` and ``k`` are the 100 and 3. ``check`` counts B."""
from math import lcm

PARAMS = {'top': 100, 'k': 3}
ANSWER = 2 ** 16
VARIANTS = [{'top': 30}, {'k': 4}, {'k': 7, 'top': 50}]


def solve(top, k):
    return 2 ** (top // lcm(2, k))


def check(top, k):
    size = 1
    for x in range(1, top + 1):
        if x % 2 == 0 and x % k == 0:
            size *= 2
    return size
