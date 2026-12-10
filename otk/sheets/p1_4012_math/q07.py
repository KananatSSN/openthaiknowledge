"""ข้อ 7 — in 19 the underlined 9 is worth 9 (option 1).

The underlined digit is in place 10^k (0 = ones). The answer is its value. ``check`` reads the digit string."""

PARAMS = {'n': 19, 'k': 0}
ANSWER = 9
VARIANTS = [{'k': 1}, {'n': 14}, {'n': 17, 'k': 1}]


def solve(n=19, k=0):
    return (n // 10 ** k % 10) * 10 ** k


def check(n=19, k=0):
    s = str(n)[::-1]
    return int(s[k] + '0' * k)
