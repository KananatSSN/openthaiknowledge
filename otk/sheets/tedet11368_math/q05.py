"""ข้อ 5 — 5, 6 and 7 stand against 4, 3 and 2.

``check`` tries all ways; n lists the numbers and c is the sum on a line."""
from itertools import permutations

PARAMS = {'n': (2, 3, 4, 5, 6, 7), 'c': 18}
ANSWER = 18
VARIANTS = [{'n': (1, 2, 3, 6, 7, 8), 'c': 18}]


def solve(n=(2, 3, 4, 5, 6, 7), c=18):
    rest = c - 9
    assert all(rest - x in n for x in n)
    return sum(max(x, rest - x) for x in n) // 2


def check(n=(2, 3, 4, 5, 6, 7), c=18):
    return max(a + b + d for a, b, d, e, f, g in permutations(n) if a + 9 + e == b + 9 + f == d + 9 + g == c)

