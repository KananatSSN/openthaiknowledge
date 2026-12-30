"""ข้อ 12 — 6,072 steps.

``check`` draws line by line; n is the number of lines."""
PARAMS = {'n': 2024}
ANSWER = 2
VARIANTS = [{'n': 2025}]


def solve(n=2024):
    return 3 * n % 10


def check(n=2024):
    at = 0
    for _ in range(n):
        at += 3
        if at > 9:
            at -= 10
    return at

