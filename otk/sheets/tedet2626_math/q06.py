"""ข้อ 6 — 3 · 48 + 24.

``check`` counts half cubits; n is the 3 whole cubits."""
PARAMS = {'n': 3}
ANSWER = 168
VARIANTS = [{'n': 5}]


def solve(n=3):
    return n * 48 + 48 // 2


def check(n=3):
    return (2 * n + 1) * 24

