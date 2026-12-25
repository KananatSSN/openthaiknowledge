"""ข้อ 49 — the figure is an L of 11 squares: 6 in the column and 6 in the row, sharing the corner x. 43 + 28 = 66 + x, so x = 5.

``down`` and ``across`` are the sums. ``check`` looks for a real filling for each x."""
from itertools import combinations

PARAMS = {'down': 43, 'across': 28}
ANSWER = 5
VARIANTS = [{'across': 30}, {'down': 36, 'across': 31}, {'down': 45, 'across': 32}]


def solve(down, across):
    return down + across - 66


def check(down, across):
    out = []
    for x in range(1, 12):
        rest = [v for v in range(1, 12) if v != x]
        if any(sum(c) + x == down and sum(rest) - sum(c) + x == across for c in combinations(rest, 5)):
            out.append(x)
    return out[0] if len(out) == 1 else None
