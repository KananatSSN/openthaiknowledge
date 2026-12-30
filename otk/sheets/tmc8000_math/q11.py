"""ข้อ 11 — The last digit is 0 and the three others are not all 0: 2³ − 1 = 7.

``check`` tests all numbers; k is the number of digits allowed."""
PARAMS = {'k': 4}
ANSWER = 7
VARIANTS = [{'k': 5}]


def solve(k=4):
    return 2 ** (k - 1) - 1


def check(k=4):
    return sum(set(str(n)) <= {'0', '1'} for n in range(2, 10 ** k, 2))
