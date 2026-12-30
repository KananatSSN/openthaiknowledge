"""ข้อ 21 — 2013 = 9 · 223 + 6, so N is 6 followed by 223 nines and N + 1 = 7000…0.

``check`` builds N digit by digit; s is the 2013."""
PARAMS = {'s': 2013}
ANSWER = 7
VARIANTS = [{'s': 2012}]


def solve(s=2013):
    return s % 9 + 1


def check(s=2013):
    digits, left = [], s
    while left:
        digits.append(min(9, left))
        left -= digits[-1]
    return int(str(int(''.join(map(str, reversed(digits)))) + 1)[0])

