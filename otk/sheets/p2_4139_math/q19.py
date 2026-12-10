"""ข้อ 19 — 7 pupils × 4 erasers = 28, leaving 40 − 28 = 12 (option 2).

The answer is have − k × each. ``check`` hands erasers out one pupil at a time."""

PARAMS = {'have': 40, 'k': 7, 'each': 4}
ANSWER = 12
VARIANTS = [{'k': 8}, {'each': 5}, {'have': 30, 'k': 6, 'each': 3}]


def solve(have=40, k=7, each=4):
    return have - k * each


def check(have=40, k=7, each=4):
    for _ in range(k):
        have -= each
    return have
