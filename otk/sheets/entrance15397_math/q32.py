"""ข้อ 32 — Profit 374x − 2.2x² − 400 is greatest at x = 85.

``check`` tries every whole number."""
PARAMS = {'tax': 22}
ANSWER = 85
VARIANTS = [{'tax': 44}]


def solve(tax=22):
    return (400 - 4 - tax) / 4.4


def check(tax=22):
    return max(range(1, 201), key=lambda x: x * (400 - 2 * x) - x * (0.2 * x + 4 + 400 / x) - tax * x)
