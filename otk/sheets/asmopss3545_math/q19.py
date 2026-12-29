"""ข้อ 19 — k = 0.7⁴ + 4·0.3·0.7³ = 0.6517, and 6·5·1·7 = 210.

``check`` goes through the 16 cases of four customers."""
from itertools import product

PARAMS = {'p': 7}                               # tenths of the customers with a card
ANSWER = 210
VARIANTS = [{'p': 6}]


def solve(p=7):
    out = 1
    for c in str(p ** 4 + 4 * (10 - p) * p ** 3):
        out *= int(c)
    return out


def check(p=7):
    k = 0
    for who in product((0, 1), repeat=4):       # 1: no card
        if sum(who) < 2:
            k += p ** (4 - sum(who)) * (10 - p) ** sum(who)
    out = 1
    while k:
        k, d = divmod(k, 10)
        out *= d
    return out
