"""ข้อ 16 — the block 5, 8, 11, 14 repeats; 30 = 4 × 7 + 2, so the 30th is 8 (option 2).

The pattern repeats the block. The answer is the k-th term. ``check`` writes the pattern out to k terms."""

PARAMS = {'period': [5, 8, 11, 14], 'k': 30}
ANSWER = 8
VARIANTS = [{'k': 31}, {'k': 32}, {'period': [9, 7, 5], 'k': 30}]


def solve(period=[5, 8, 11, 14], k=30):
    return period[(k - 1) % len(period)]


def check(period=[5, 8, 11, 14], k=30):
    out = []
    while len(out) < k:
        out += period
    return out[k - 1]
