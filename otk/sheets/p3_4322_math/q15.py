"""ข้อ 15 — the block 10, 9, 8 repeats; 18 = 3 × 6, so the 18th is 8 (option 3).

The pattern repeats the block. The answer is the k-th term. ``check`` writes the pattern out to k terms."""

PARAMS = {'period': [10, 9, 8], 'k': 18}
ANSWER = 8
VARIANTS = [{'k': 19}, {'k': 20}, {'period': [2, 4], 'k': 9}]


def solve(period=[10, 9, 8], k=18):
    return period[(k - 1) % len(period)]


def check(period=[10, 9, 8], k=18):
    out = []
    while len(out) < k:
        out += period
    return out[k - 1]
