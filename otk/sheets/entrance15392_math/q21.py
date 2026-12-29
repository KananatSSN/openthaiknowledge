"""ข้อ 21 — x = log 3^((−2 − 4)/3) = −2 log 3 and y = log(25/8 · 9/25 · 24/9) = log 3.

``check`` uses decimals."""
from math import log10

PARAMS = {'e': 4}                               # 27^(−e/3)
ANSWER = -2
VARIANTS = [{'e': 1}]


def solve(e=4):
    return (-2 - e) / 3


def check(e=4):
    x = log10((1 / 9 * 27 ** (-e / 3)) ** (1 / 3))
    return x / (log10(25 / 8) - 2 * log10(5 / 3) + log10(24 / 9))
