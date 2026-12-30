"""ข้อ 18 — One seat stays empty: 11!/(2!4!5!) + 11!/(3!3!5!) + 11!/(3!4!4!) = 12!/(3!4!5!) = 27,720.

``check`` places the children one at a time; the parameters are the free seats."""
from functools import lru_cache
from math import factorial

PARAMS = {'a': 3, 'b': 4, 'c': 5}
ANSWER = 27720
VARIANTS = [{'a': 2, 'b': 3, 'c': 4}]


def solve(a=3, b=4, c=5):
    # an extra child takes the empty seat
    return factorial(a + b + c) // (factorial(a) * factorial(b) * factorial(c))


def check(a=3, b=4, c=5):
    @lru_cache(None)
    def ways(left, x, y, z):
        if left == 0:
            return 1
        return sum(ways(left - 1, *t) for t in ((x - 1, y, z), (x, y - 1, z), (x, y, z - 1)) if min(t) >= 0)
    return ways(a + b + c - 1, a, b, c)
