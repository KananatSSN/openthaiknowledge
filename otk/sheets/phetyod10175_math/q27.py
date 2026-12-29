"""ข้อ 27 — 1/log_{a}10 = log a, and the product of the aₙ telescopes to log 32768/log 2 = 15.

``check`` adds the logarithms."""
from math import log, log10

PARAMS = {'top': 32769}
ANSWER = 15
VARIANTS = [{'top': 1025}]


def solve(top=32769):
    return (top - 1).bit_length() - 1


def check(top=32769):
    return 10 ** sum(log10(log(n - 1) / log(n - 2)) for n in range(4, top + 1))
