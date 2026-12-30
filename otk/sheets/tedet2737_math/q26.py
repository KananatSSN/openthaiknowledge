"""ข้อ 26 — 12, 24, 36 and 48.

``check`` tries the digits; k is four times the factor."""
PARAMS = {'k': 7}
ANSWER = 120
VARIANTS = [{'k': 16}]


def solve(k=7):
    return sum(n for n in range(10, 100) if 4 * int(str(n)[::-1]) == k * n)


def check(k=7):
    return sum(10 * a + b for a in range(1, 10) for b in range(10) if 4 * (10 * b + a) == k * (10 * a + b))

