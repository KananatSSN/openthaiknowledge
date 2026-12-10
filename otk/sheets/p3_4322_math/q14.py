"""ข้อ 14 — the block 35, 25, 15 repeats; 15 = 3 × 5, so the 15th is 15 (option 4).

The pattern repeats the block. The answer is the k-th term. ``check`` writes the pattern out to k terms."""

PARAMS = {'period': [35, 25, 15], 'k': 15}
ANSWER = 15
VARIANTS = [{'k': 16}, {'k': 17}, {'period': [4, 8, 12, 16], 'k': 15}]


def solve(period=[35, 25, 15], k=15):
    return period[(k - 1) % len(period)]


def check(period=[35, 25, 15], k=15):
    out = []
    while len(out) < k:
        out += period
    return out[k - 1]
