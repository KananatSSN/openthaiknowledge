"""ข้อ 23 — 10⁹³ − 93 is 91 nines followed by 07: 819 + 7 = 826.

``check`` writes the number out."""
PARAMS = {'k': 93}
ANSWER = 826
VARIANTS = [{'k': 50}]


def solve(k=93):
    tail = 100 - k
    return 9 * (k - 2) + tail // 10 + tail % 10


def check(k=93):
    return sum(map(int, str(10 ** k - k)))
