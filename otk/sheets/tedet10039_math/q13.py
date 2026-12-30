"""ข้อ 13 — The empty tank weighs 1/3.

``check`` fills it up again; h is the weight of the half full tank in 24ths."""
from fractions import Fraction

PARAMS = {'h': 21}
ANSWER = 4
VARIANTS = [{'h': 20}]


def solve(h=21):
    x = 2 * Fraction(h, 24) - Fraction(17, 12)
    return x.numerator + x.denominator


def check(h=21):
    # 24ths: tank t and half of the water w with t + 2w = 34, t + w = h
    w = 34 - h
    t = h - w
    k = max(k for k in range(1, 25) if t % k == 0 and 24 % k == 0)
    return t // k + 24 // k

