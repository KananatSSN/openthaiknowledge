"""ข้อ 33 — each wash turns m into 2m + 10, so after k washes m = 11·2^k − 10; it passes 1,000,000 first at k = 17.

The answer is k. ``check`` washes until it passes."""

PARAMS = {'start': 1, 'bonus': 10, 'goal': 1000000}
ANSWER = 17
VARIANTS = [{'goal': 1000}, {'bonus': 5}, {'start': 10, 'goal': 50000}]


def solve(start=1, bonus=10, goal=1000000):
    k = 0
    while (start + bonus) * 2 ** k - bonus <= goal:
        k += 1
    return k


def check(start=1, bonus=10, goal=1000000):
    m, k = start, 0
    while m <= goal:
        m = m + m + bonus
        k += 1
    return k
