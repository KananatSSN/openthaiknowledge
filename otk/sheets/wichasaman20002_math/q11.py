"""ข้อ 11 — b/a = 10/9 > 1 and a/c = 10/9 > 1, so c < a < b.

The answer is the names in increasing order of 9^p · 10^q. ``solve`` compares logarithms; ``check``
compares the exact integers."""

import math

PARAMS = {'nums': (('a', 99, 100), ('b', 98, 101), ('c', 100, 99))}
ANSWER = ('c', 'a', 'b')
VARIANTS = [{'nums': (('a', 50, 50), ('b', 60, 40), ('c', 40, 59))},
            {'nums': (('a', 10, 1), ('b', 1, 10), ('c', 5, 5))},
            {'nums': (('a', 22, 20), ('b', 20, 22), ('c', 21, 21))}]


def solve(nums=PARAMS['nums']):
    return tuple(n for n, p, q in sorted(nums, key=lambda t: t[1] * math.log(9) + t[2] * math.log(10)))


def check(nums=PARAMS['nums']):
    return tuple(n for n, p, q in sorted(nums, key=lambda t: 9 ** t[1] * 10 ** t[2]))
