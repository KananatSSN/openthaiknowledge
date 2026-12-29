"""ข้อ 20 — 63 + 42 − 21.

``check`` tests each number."""
from math import lcm

PARAMS = {'a': 8, 'b': 12}
ANSWER = 84
VARIANTS = [{'a': 6}, {'b': 10}]


def solve(a=8, b=12):
    def n(k):
        return 600 // k - 99 // k
    return n(a) + n(b) - n(lcm(a, b))


def check(a=8, b=12):
    return sum(x % a == 0 or x % b == 0 for x in range(100, 601))
