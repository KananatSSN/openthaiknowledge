"""ข้อ 6 — the thousands digit of 48,093 is 8, worth 8,000 (option 2).

The answer is (digit, value) in the place 10^k. ``check`` reads the digit string instead."""

PARAMS = {'n': 48093, 'k': 3}
ANSWER = (8, 8000)
VARIANTS = [{'n': 41093}, {'k': 4}, {'n': 70562, 'k': 1}]


def solve(n=48093, k=3):
    d = n // 10 ** k % 10
    return (d, d * 10 ** k)


def check(n=48093, k=3):
    s = str(n)
    d = int(s[len(s) - 1 - k])
    return (d, int(str(d) + '0' * k))
