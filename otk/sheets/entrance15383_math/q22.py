"""ข้อ 22 — 2t² − 17t + 8 = 0 gives 2ˣ = 8 or 1/2: a = 3 − 1 = 2 and log₂ 8 = 3.

``check`` tests whole x in the equation."""
from fractions import Fraction as F
from math import log

PARAMS = {'p': 17, 'q': 8}                      # 2^(2x + 1) − p · 2ˣ = −q
ANSWER = 3
VARIANTS = [{'p': 34, 'q': 32}, {'p': 260, 'q': 512}]


def solve(p=17, q=8):
    return log(8) / log(log(q / 2) / log(2))    # the product of the two values of 2ˣ is q/2


def check(p=17, q=8):
    a = sum(x for x in range(-20, 21) if 2 * F(4) ** x - p * F(2) ** x == -q)
    return next(k / 60 for k in range(1, 1000) if abs(a ** (k / 60) - 8) < 1e-9)
