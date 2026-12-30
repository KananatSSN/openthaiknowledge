"""ข้อ 25 — 1/(√(n + 1) − √n)² = (√(n + 1) + √n)² = 2n + 1 + 2√(n(n + 1)) lies between 4n + 1 and 4n + 2: 8046 + 10218 = 18264.

``check`` works with whole square roots; a and b are the 2554 and the 2011."""
from math import isqrt

PARAMS = {'a': 2554, 'b': 2011}
ANSWER = 18264
VARIANTS = [{'a': 100, 'b': 50}]


def solve(a=2554, b=2011):
    return (4 * a + 2) + (4 * b + 2)


def check(a=2554, b=2011):
    def low(n):                                             # whole part of 2n + 1 + √(4n(n + 1))
        return 2 * n + 1 + isqrt(4 * n * (n + 1))
    return low(a) + 1 + low(b) + 1

