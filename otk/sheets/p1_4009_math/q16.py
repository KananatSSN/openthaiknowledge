"""ข้อ 16 — in 98 the underlined 9 is worth 90 (option 1).

The underlined digit is in place 10^k (0 = ones). The answer is its value. ``check`` reads the digit string."""

PARAMS = {'n': 98, 'k': 1}
ANSWER = 90
VARIANTS = [{'k': 0}, {'n': 39}, {'n': 51, 'k': 0}]


def solve(n=98, k=1):
    return (n // 10 ** k % 10) * 10 ** k


def check(n=98, k=1):
    s = str(n)[::-1]
    return int(s[k] + '0' * k)
