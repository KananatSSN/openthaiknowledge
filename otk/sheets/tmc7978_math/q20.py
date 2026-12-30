"""ข้อ 20 — 2020 = 9 · 224 + 4, so N is 4 followed by 224 nines and N + 1 = 5000…0.

``check`` builds N digit by digit; s is the 2020."""
PARAMS = {'s': 2020}
ANSWER = 5
VARIANTS = [{'s': 2025}]


def solve(s=2020):
    return s % 9 + 1


def check(s=2020):
    digits, left = [], s
    while left:
        digits.append(min(9, left))
        left -= digits[-1]
    return int(str(int(''.join(map(str, reversed(digits)))) + 1)[0])

