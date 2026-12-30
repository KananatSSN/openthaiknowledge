"""ข้อ 2 — 5,000 − 2,800 − 1,500.

``check`` takes the water out step by step; n is the number of fillings."""
PARAMS = {'n': 8}
ANSWER = 700
VARIANTS = [{'n': 7}]


def solve(n=8):
    return 5000 - 350 * n - 1500


def check(n=8):
    left = 5 * 1000 - (1000 + 500)
    for _ in range(n):
        left -= 350
    return left

