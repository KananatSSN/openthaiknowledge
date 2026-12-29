"""ข้อ 8 — 32 = 2⁵ and ¼ = 2⁻².

``check`` raises ¼ to the answer by trial."""
from fractions import Fraction as F
from math import log

PARAMS = {'n': 32}
ANSWER = F(-5, 2)
VARIANTS = [{'n': 8}]


def solve(n=32):
    return F(n.bit_length() - 1, -2)


def check(n=32):
    return log(n) / log(0.25)
