"""ข้อ 15 — in 28 the underlined 8 is worth 8 (option 2).

The underlined digit is in place 10^k (0 = ones). The answer is its value. ``check`` reads the digit string."""

PARAMS = {'n': 28, 'k': 0}
ANSWER = 8
VARIANTS = [{'k': 1}, {'n': 83}, {'n': 47, 'k': 1}]


def solve(n=28, k=0):
    return (n // 10 ** k % 10) * 10 ** k


def check(n=28, k=0):
    s = str(n)[::-1]
    return int(s[k] + '0' * k)
