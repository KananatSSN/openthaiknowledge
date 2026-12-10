"""ข้อ 7 — the block 221, 231, 241 repeats; 25 = 3 × 8 + 1, so the 25th is 221 (option 2).

The pattern repeats the block. The answer is the k-th term. ``check`` writes the pattern out to k terms."""

PARAMS = {'period': [221, 231, 241], 'k': 25}
ANSWER = 221
VARIANTS = [{'k': 26}, {'k': 30}, {'period': [5, 7, 9, 11], 'k': 22}]


def solve(period=[221, 231, 241], k=25):
    return period[(k - 1) % len(period)]


def check(period=[221, 231, 241], k=25):
    out = []
    while len(out) < k:
        out += period
    return out[k - 1]
