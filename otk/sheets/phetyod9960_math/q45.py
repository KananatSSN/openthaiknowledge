"""ข้อ 45 — Consecutive equations give xₖ₊₄ − xₖ = 7 (indices mod 63); from x₁ to x₆₃ takes 47 steps: 329.

The printed key gives 319, and the printed right sides contradict each other (the 60th would be 416, not 488); only the
common step of 7 is used here. ``check`` walks round the circle."""
PARAMS = {'step': 7}
ANSWER = 329
VARIANTS = [{'step': 5}]


def solve(step=7):
    return 62 * 16 % 63 * step


def check(step=7):
    k, total = 1, 0
    while k != 63:
        k, total = (k + 4 - 1) % 63 + 1, total + step
    return total
