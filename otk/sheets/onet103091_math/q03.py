"""ข้อ 3 — 2 of the 8 parts: 22000 · 2/8 = 5500.

``check`` hands the money out in rounds of 5, 2 and 1; s is the salary."""
PARAMS = {'s': 22000}
ANSWER = 5500
VARIANTS = [{'s': 18000}]


def solve(s=22000):
    return s * 2 / 8


def check(s=22000):
    left, gran = s, 0
    while left:
        left, gran = left - 8, gran + 2
    return gran

