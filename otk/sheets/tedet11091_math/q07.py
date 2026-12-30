"""ข้อ 7 — 95.1 and 14.8.

``check`` chooses the digits place by place; d lists the digits."""
from itertools import permutations

PARAMS = {'d': (2, 4, 5, 7, 9)}
ANSWER = 803
VARIANTS = [{'d': (1, 4, 5, 7, 9)}]


def solve(d=(2, 4, 5, 7, 9)):
    x = [100 * a + 10 * b + c - 10 * e - f for a, b, c, e, f in permutations(d)]
    return max(x) - min(x)


def check(d=(2, 4, 5, 7, 9)):
    s = sorted(d)
    most = 100 * s[4] + 10 * s[3] + s[2] - 10 * s[0] - s[1]
    least = 100 * s[0] + 10 * s[1] + s[2] - 10 * s[4] - s[3]
    return most - least

