"""ข้อ 7 — Odd numbers: 2 · 9 − 1.

``check`` goes on row by row; k is the row."""
PARAMS = {'k': 9}
ANSWER = 17
VARIANTS = [{'k': 12}]


def solve(k=9):
    return 2 * k - 1


def check(k=9):
    row = 1
    for _ in range(k - 1):
        row += 2
    return row

