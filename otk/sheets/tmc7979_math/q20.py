"""ข้อ 20 — 2563 = 9 · 284 + 7, so N is 7 followed by 284 nines and N + 1 = 8000…0 with the digit sum 8.

``check`` builds N digit by digit; s is the 2563."""
PARAMS = {'s': 2563}
ANSWER = 8
VARIANTS = [{'s': 2564}]


def solve(s=2563):
    return s % 9 + 1


def check(s=2563):
    digits, left = [], s
    while left:
        digits.append(min(9, left))
        left -= digits[-1]
    n = int(''.join(map(str, reversed(digits))))
    return sum(map(int, str(n + 1)))

