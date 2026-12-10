"""ข้อ 1 — 1 ten + 2 ones = 12 (option 1).

The answer is 10 × tens + ones. ``check`` writes the digits side by side."""

PARAMS = {'tens': 1, 'ones': 2}
ANSWER = 12
VARIANTS = [{'ones': 7}, {'tens': 3}, {'tens': 5, 'ones': 0}]


def solve(tens=1, ones=2):
    return 10 * tens + ones


def check(tens=1, ones=2):
    return int(str(tens) + str(ones))
