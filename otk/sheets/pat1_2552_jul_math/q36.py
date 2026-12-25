"""ข้อ 36 — 450 even numbers less the 150 multiples of 6: 300.

``a`` and ``b`` are the 2 and 3. ``check`` tests every number."""
from math import lcm

PARAMS = {'a': 2, 'b': 3}
ANSWER = 300
VARIANTS = [{'a': 3, 'b': 2}, {'a': 5}, {'b': 4}]


def solve(a, b):
    count = lambda k: 999 // k - 99 // k
    return count(a) - count(lcm(a, b))


def check(a, b):
    return sum(n % a == 0 and n % b != 0 for n in range(100, 1000))
