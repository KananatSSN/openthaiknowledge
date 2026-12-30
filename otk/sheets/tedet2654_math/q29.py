"""ข้อ 29 — 225, 450 and 675.

``check`` tests all numbers; k is the 9 times."""
PARAMS = {'k': 9}
ANSWER = 3
VARIANTS = [{'k': 6}]


def solve(k=9):
    return sum(100 * h % (k - 1) == 0 and 10 <= 100 * h // (k - 1) < 100 for h in range(1, 10))


def check(k=9):
    return sum(v % 100 >= 10 and v == k * (v % 100) for v in range(100, 1000))

