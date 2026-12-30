"""ข้อ 9 — 1.4 · 1.4 = 1.96 = 49 : 25.

``check`` starts from an amount of money; p is the 40 per cent."""
from fractions import Fraction

PARAMS = {'p': 40}
ANSWER = Fraction(49, 25)
VARIANTS = [{'p': 20}]


def solve(p=40):
    return Fraction(100 + p, 100) ** 2


def check(p=40):
    kawi = 10000
    khanittha = kawi + kawi * p // 100
    return Fraction(khanittha + khanittha * p // 100, kawi)

