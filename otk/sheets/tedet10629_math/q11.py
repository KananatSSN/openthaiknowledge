"""ข้อ 11 — 26 ÷ 4 and 62 ÷ 4.

``check`` divides step by step; c lists the cards."""
from itertools import permutations

PARAMS = {'c': (2, 4, 6)}
ANSWER = 2
VARIANTS = [{'c': (3, 4, 6)}]


def solve(c=(2, 4, 6)):
    return sum((10 * a + b) % d != 0 for a, b, d in permutations(c))


def check(c=(2, 4, 6)):
    count = 0
    for d in c:
        x, y = (k for k in c if k != d)
        for n in (10 * x + y, 10 * y + x):
            while n >= d:
                n -= d
            count += n > 0
    return count

