"""ข้อ 7 — in 20 the underlined 0 is in the ones place: worth 0 (option 2).

The underlined digit is in place 10^k (0 = ones). The answer is its value. ``check`` reads the digit string."""

PARAMS = {'n': 20, 'k': 0}
ANSWER = 0
VARIANTS = [{'k': 1}, {'n': 17}, {'n': 19, 'k': 1}]


def solve(n=20, k=0):
    return (n // 10 ** k % 10) * 10 ** k


def check(n=20, k=0):
    s = str(n)[::-1]
    return int(s[k] + '0' * k)
