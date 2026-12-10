"""ข้อ 12 — the block 6, 6, 6, 7 repeats; 18 = 4 × 4 + 2, so the 18th is 6 (option 2).

The pattern repeats the block. The answer is the k-th term. ``check`` writes the pattern out to k terms."""

PARAMS = {'period': [6, 6, 6, 7], 'k': 18}
ANSWER = 6
VARIANTS = [{'k': 20}, {'k': 24}, {'period': [1, 2, 3], 'k': 17}]


def solve(period=[6, 6, 6, 7], k=18):
    return period[(k - 1) % len(period)]


def check(period=[6, 6, 6, 7], k=18):
    out = []
    while len(out) < k:
        out += period
    return out[k - 1]
