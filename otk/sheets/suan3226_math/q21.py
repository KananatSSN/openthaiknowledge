"""ข้อ 21 — a heptagon's angles sum to (7 − 2) × 180 = 900°.

The answer is the sum. ``check`` adds exterior turns."""

PARAMS = {'n': 7}
ANSWER = 900
VARIANTS = [{'n': 6}, {'n': 8}, {'n': 12}]


def solve(n=7):
    return (n - 2) * 180


def check(n=7):
    return n * 180 - 360
