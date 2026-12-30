"""ข้อ 26 — Multiples of 18, of 30 and of 90 from 0 to 100000: 5556 + 3334 − 1112 = 7778.

``check`` tests every number; last is the bound."""
PARAMS = {'last': 100000}
ANSWER = 7778
VARIANTS = [{'last': 50000}]


def solve(last=100000):
    return last // 18 + last // 30 - last // 90 + 1


def check(last=100000):
    return sum(n % 9 == 0 or n % 15 == 0 for n in range(0, last + 1, 2))
