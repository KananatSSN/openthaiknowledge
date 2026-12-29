"""ข้อ 22 — One ขนมเปียกปูน is fixed at the bow; the other nine: 9!/(5! 1! 3!) = 504.

``check`` counts the lines one piece at a time."""
from functools import lru_cache
from math import factorial

PARAMS = {'a': 5, 'b': 2, 'c': 3}
ANSWER = 504
VARIANTS = [{'a': 4, 'b': 2, 'c': 2}]


def solve(a=5, b=2, c=3):
    return factorial(a + b + c - 1) // (factorial(a) * factorial(b - 1) * factorial(c))


def check(a=5, b=2, c=3):
    @lru_cache(None)
    def lines(x, y, z):
        if min(x, y, z) < 0:
            return 0
        return 1 if x + y + z == 0 else lines(x - 1, y, z) + lines(x, y - 1, z) + lines(x, y, z - 1)
    return lines(a, b - 1, c)
