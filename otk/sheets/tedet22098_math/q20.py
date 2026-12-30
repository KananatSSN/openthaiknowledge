"""ข้อ 20 — 8, 9 and 10.

``check`` looks at the middle number; k is the 5."""
PARAMS = {'k': 5}
ANSWER = 27
VARIANTS = [{'k': 7}]


def solve(k=5):
    return next(3 * n + 3 for n in range(2, 9999, 2) if (n + 1) % 3 == 0 and (n + 2) % k == 0)


def check(k=5):
    middle = 3
    while (middle - 1) % 2 or (middle + 1) % k:
        middle += 3
    return middle - 1 + middle + middle + 1

