"""ข้อ 13 — the pattern repeats every 5 shapes and 2568 leaves 3, so it is the third shape, the plain square.

The answer is the shape's place in the block (1–5). ``check`` writes out the pattern."""

PARAMS = {'n': 2568, 'period': 5}
ANSWER = 3
VARIANTS = [{'n': 2570}, {'n': 2024}, {'period': 4}]


def solve(n=2568, period=5):
    r = n % period
    return r if r else period


def check(n=2568, period=5):
    pat = list(range(1, period + 1))
    seq = []
    while len(seq) < n:
        seq += pat
    return seq[n - 1]
