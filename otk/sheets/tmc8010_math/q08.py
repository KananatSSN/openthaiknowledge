"""ข้อ 8 — The remainders are 0, 1, …, 5 in some order, with the sum 15, which leaves 3.

``check`` computes the power; k is the number of terms."""
PARAMS = {'k': 6}
ANSWER = 3
VARIANTS = [{'k': 5}]


def solve(k=6):
    return sum((3 + j) % 6 for j in range(1, k + 1)) % 6


def check(k=6):
    n = 3 ** 2023
    return sum((n + j) % 6 for j in range(1, k + 1)) % 6
