"""ข้อ 1 — 25 − 18 + 10.

``check`` reads the binary numbers digit by digit; k is the 18."""
PARAMS = {'k': 18}
ANSWER = 17
VARIANTS = [{'k': 9}]


def solve(k=18):
    return 0b11001 - k + 0b1010


def check(k=18):
    value = lambda s: sum(2 ** i for i, c in enumerate(reversed(s)) if c == '1')
    return value('11001') + value('1010') - k

