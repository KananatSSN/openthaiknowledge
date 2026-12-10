"""ข้อ 8 — in 18 the underlined 1 is in the tens place: worth 10 (option 1).

The underlined digit is in place 10^k (0 = ones). The answer is its value. ``check`` reads the digit string."""

PARAMS = {'n': 18, 'k': 1}
ANSWER = 10
VARIANTS = [{'k': 0}, {'n': 20}, {'n': 13, 'k': 0}]


def solve(n=18, k=1):
    return (n // 10 ** k % 10) * 10 ** k


def check(n=18, k=1):
    s = str(n)[::-1]
    return int(s[k] + '0' * k)
