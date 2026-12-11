"""ข้อ 23 — sets 1 to 49 hold 1 + 2 + … + 49 = 1,225 numbers, so set 50 starts at 1,226.

The answer is the least member of set k. ``check`` builds the sets."""

PARAMS = {'k': 50}
ANSWER = 1226
VARIANTS = [{'k': 1}, {'k': 10}, {'k': 100}]


def solve(k=50):
    return k * (k - 1) // 2 + 1


def check(k=50):
    nxt = 1
    for size in range(1, k):
        nxt += size
    return nxt
