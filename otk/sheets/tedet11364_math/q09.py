"""ข้อ 9 — (511 + 1)/2.

``check`` adds the numbers; k is the exponent 9."""
PARAMS = {'k': 9}
ANSWER = 256
VARIANTS = [{'k': 7}]


def solve(k=9):
    return 2 ** k // 2


def check(k=9):
    return sum(n if n % 2 else -n for n in range(1, 2 ** k))

