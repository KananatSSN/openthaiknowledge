"""ข้อ 30 — Always taken are 4, 5, 6, 9 and 2, 3, 4, 7, 8, 9, in both 4 and 9.

``check`` tests all 1,024 ways to fill the chairs; g is the second round."""
from itertools import product

PARAMS = {'g': (4, 4)}
ANSWER = 36
VARIANTS = [{'g': (4, 3)}]


def solve(g=(4, 4)):
    def always(groups):
        # a chair is sure if it belongs to a group both in its first and in its last position
        spare = 10 - sum(groups) - (len(groups) - 1)
        sure, start = set(), 1
        for size in groups:
            sure |= set(range(start + spare, start + size))
            start += size + 1
        return sure


    result = 1
    for chair in always((1, 4, 2)) & always(g):
        result *= chair
    return result


def check(g=(4, 4)):
    sure = set(range(1, 11))
    for fill in product('-X', repeat=10):
        if tuple(len(x) for x in ''.join(fill).replace('-', ' ').split()) in ((1, 4, 2), g):
            sure &= {k for k, x in enumerate(fill, 1) if x == 'X'}
    result = 1
    for chair in sure:
        result *= chair
    return result
