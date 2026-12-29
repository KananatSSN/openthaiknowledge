"""ข้อ 43 — x = 30k + r: the left side exceeds x by k plus a number fixed by r, so each r = 0, …, 29 gives one solution: 30.

``check`` counts over a long range."""
PARAMS = {'c': 5}
ANSWER = 30
VARIANTS = [{'c': 7}]


def solve(c=5):
    n = 2 * 3 * c
    assert abs(n // 2 + n // 3 + n // c - n) == 1
    return n


def check(c=5):
    return sum(x // c + x // 3 + x // 2 == x for x in range(-5000, 5001))
