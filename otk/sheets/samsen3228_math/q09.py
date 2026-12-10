"""ข้อ 9 — 111111111² = 12345678987654321, whose digits add to 1 + … + 9 + … + 1 = 81.

The answer is the digit sum. ``n`` is the number of ones. ``check`` multiplies."""

PARAMS = {'n': 9}
ANSWER = 81
VARIANTS = [{'n': 5}, {'n': 7}, {'n': 3}]


def solve(n=9):
    return n * n


def check(n=9):
    r = int('1' * n)
    return sum(int(c) for c in str(r * r))
