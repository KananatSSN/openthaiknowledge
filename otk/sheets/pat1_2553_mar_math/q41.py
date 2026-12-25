"""ข้อ 41 — president and vice-president side by side: 2·5! = 240. In 2·4! = 48 of these the secretary is on the other side of the
vice-president: 192.

``n`` people sit at the table. ``check`` lists the places (at most three named people matter)."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 7}
ANSWER = 192
VARIANTS = [{'n': 5}, {'n': 6}, {'n': 9}]


def solve(n):
    return 2 * factorial(n - 2) - 2 * factorial(n - 3)


def check(n):
    good = 0
    for v, s in permutations(range(1, n), 2):             # the president on chair 0
        beside = lambda a, b: (a - b) % n in (1, n - 1)
        good += beside(0, v) and not beside(s, v)
    return good * factorial(n - 3)
