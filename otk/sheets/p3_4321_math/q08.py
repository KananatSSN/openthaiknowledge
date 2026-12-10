"""ข้อ 8 — the block 6, 5, 4 repeats; 19 = 3 × 6 + 1, so the 19th is 6 (option 1).

The pattern repeats the block. The answer is the k-th term. ``check`` writes the pattern out to k terms."""

PARAMS = {'period': [6, 5, 4], 'k': 19}
ANSWER = 6
VARIANTS = [{'k': 20}, {'k': 21}, {'period': [1, 2, 3, 4, 5], 'k': 33}]


def solve(period=[6, 5, 4], k=19):
    return period[(k - 1) % len(period)]


def check(period=[6, 5, 4], k=19):
    out = []
    while len(out) < k:
        out += period
    return out[k - 1]
