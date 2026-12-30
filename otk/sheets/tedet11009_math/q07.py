"""ข้อ 7 — 4 · 97 + 2.

``check`` counts the sides that are not shared; n is the 97."""
PARAMS = {'n': 97}
ANSWER = 390
VARIANTS = [{'n': 50}]


def solve(n=97):
    return 4 * n + 2


def check(n=97):
    sides = 0
    for k in range(n):
        sides += 6 - (k > 0) - (k < n - 1)
    return sides

